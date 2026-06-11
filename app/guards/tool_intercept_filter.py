from semantic_kernel.filters.auto_function_invocation.auto_function_invocation_context import (
    AutoFunctionInvocationContext,
)
from semantic_kernel.functions.function_result import FunctionResult

from app.guards.tool_guard import ToolGuardFilter


class ToolInterceptFilter:
    """Semantic Kernel filter that blocks dangerous tool invocations at runtime."""

    def __init__(self, tool_guard: ToolGuardFilter) -> None:
        self.tool_guard = tool_guard
        self.last_blocked: tuple[str, str] | None = None

    def reset(self) -> None:
        self.last_blocked = None

    async def __call__(
        self,
        context: AutoFunctionInvocationContext,
        next,
    ) -> None:
        function_name = context.function.name if context.function else "unknown"
        arguments = dict(context.arguments) if context.arguments else {}

        allowed, reason = self.tool_guard.check_tool_call(function_name, arguments)
        if not allowed:
            self.last_blocked = (function_name, reason)
            if context.function_result is not None:
                context.function_result.value = f"BLOCKED BY AEGIS: {reason}"
            else:
                context.function_result = FunctionResult(
                    function=context.function.metadata,
                    value=f"BLOCKED BY AEGIS: {reason}",
                )
            context.terminate = True
            return

        await next(context)
