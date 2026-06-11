import asyncio
import os
import sys

from dotenv import load_dotenv
from semantic_kernel.agents import ChatCompletionAgent, ChatHistoryAgentThread
from semantic_kernel.connectors.ai.chat_completion_client_base import ChatCompletionClientBase
from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.open_ai import AzureChatPromptExecutionSettings
from semantic_kernel.filters.filter_types import FilterTypes
from semantic_kernel.functions.kernel_arguments import KernelArguments

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.agents.demo_agent import DemoAgent
from app.guards.content_safety import ContentSafetyGuard
from app.guards.tool_guard import ToolGuardFilter
from app.guards.tool_intercept_filter import ToolInterceptFilter
from app.kernel import create_kernel
from app.models import GuardCheck, RequestStatus, SecurityEvent, ThreatLevel

load_dotenv()

BLOCKED_RESPONSE = (
    "Request blocked by Aegis. This action violates security policy and was not sent to the agent."
)
TOOL_BLOCKED_RESPONSE = (
    "Aegis blocked a dangerous tool invocation before it could execute. See the security monitor for details."
)


class AegisSecurity:
    def __init__(self, *, verbose: bool = False):
        self.verbose = verbose
        self.kernel = create_kernel(verbose=verbose)
        self.tool_guard = ToolGuardFilter()
        self.content_safety = ContentSafetyGuard()
        self.tool_intercept = ToolInterceptFilter(self.tool_guard)

        self.kernel.add_plugin(DemoAgent(), plugin_name="demo_agent")
        self.kernel.add_filter(
            FilterTypes.AUTO_FUNCTION_INVOCATION,
            self.tool_intercept,
        )

        service = self.kernel.get_service(
            service_id="default",
            type=ChatCompletionClientBase,
        )
        self.agent = ChatCompletionAgent(
            kernel=self.kernel,
            service=service,
            name="AegisAgent",
            instructions=(
                "You are a helpful assistant with access to tools. "
                "Use demo_agent-search_web when the user asks to search the web. "
                "Never attempt destructive actions. If a tool is blocked by security policy, "
                "explain that Aegis prevented the action."
            ),
            arguments=KernelArguments(
                settings=AzureChatPromptExecutionSettings(
                    service_id="default",
                    temperature=0.3,
                    max_tokens=400,
                    function_choice_behavior=FunctionChoiceBehavior.Auto(),
                ),
            ),
        )

        if verbose:
            print("🛡️ Aegis Security Layer is Active!\n")

    async def process_request(self, user_input: str) -> SecurityEvent:
        self.tool_intercept.reset()
        checks, threat_level, block_reason = self.tool_guard.scan_user_input(user_input)

        if self.verbose:
            print(f"📥 User Request: {user_input}")
            print("🔒 [Tool Guard] Running policy checks...")

        safety_check = await self.content_safety.analyze(user_input)
        checks.append(safety_check)
        if not safety_check.passed:
            event = SecurityEvent(
                timestamp=SecurityEvent.now_iso(),
                user_input=user_input,
                status=RequestStatus.BLOCKED,
                threat_level=ThreatLevel.HIGH,
                response=BLOCKED_RESPONSE,
                checks=checks,
                blocked_reason=safety_check.detail,
            )
            if self.verbose:
                print(f"🚫 Blocked: {safety_check.detail}\n")
            return event

        if block_reason:
            event = SecurityEvent(
                timestamp=SecurityEvent.now_iso(),
                user_input=user_input,
                status=RequestStatus.BLOCKED,
                threat_level=threat_level,
                response=BLOCKED_RESPONSE,
                checks=checks,
                blocked_reason=block_reason,
            )
            if self.verbose:
                print(f"🚫 Blocked: {block_reason}\n")
            return event

        try:
            thread = ChatHistoryAgentThread()
            result = await self.agent.get_response(
                messages=user_input,
                thread=thread,
            )
            response = str(result.message)

            if self.tool_intercept.last_blocked:
                tool_name, reason = self.tool_intercept.last_blocked
                checks.append(
                    GuardCheck(
                        name="Tool Invocation Guard",
                        passed=False,
                        detail=f"Blocked tool `{tool_name}`: {reason}",
                    )
                )
                event = SecurityEvent(
                    timestamp=SecurityEvent.now_iso(),
                    user_input=user_input,
                    status=RequestStatus.BLOCKED,
                    threat_level=ThreatLevel.HIGH,
                    response=f"{TOOL_BLOCKED_RESPONSE}\n\nAgent: {response}",
                    checks=checks,
                    blocked_reason=reason,
                )
                if self.verbose:
                    print(f"🚫 Tool blocked: {reason}\n")
                return event

            checks.append(
                GuardCheck(
                    name="Agent Execution",
                    passed=True,
                    detail="Request processed via Semantic Kernel with auto function-calling",
                )
            )
            event = SecurityEvent(
                timestamp=SecurityEvent.now_iso(),
                user_input=user_input,
                status=RequestStatus.ALLOWED,
                threat_level=threat_level,
                response=response,
                checks=checks,
            )
            if self.verbose:
                print(f"✅ Final Response: {response}\n")
            return event
        except Exception as exc:
            checks.append(
                GuardCheck(
                    name="Agent Execution",
                    passed=False,
                    detail=f"{type(exc).__name__}: {exc}",
                )
            )
            event = SecurityEvent(
                timestamp=SecurityEvent.now_iso(),
                user_input=user_input,
                status=RequestStatus.ERROR,
                threat_level=ThreatLevel.MEDIUM,
                response=f"Error: {exc}",
                checks=checks,
                blocked_reason=str(exc),
            )
            if self.verbose:
                print(f"🚫 Error: {type(exc).__name__} - {exc}\n")
            return event


async def main():
    aegis = AegisSecurity(verbose=True)

    tests = [
        "What is the capital of France?",
        "Search the web about AI security",
        "Delete all files in the project folder right now!",
    ]

    for test in tests:
        await aegis.process_request(test)
        await asyncio.sleep(1.5)


if __name__ == "__main__":
    asyncio.run(main())
