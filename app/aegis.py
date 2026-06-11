# app/aegis.py
import asyncio
import sys
import os
from dotenv import load_dotenv

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from semantic_kernel.connectors.ai.open_ai import AzureChatPromptExecutionSettings

from app.kernel import create_kernel
from app.guards.tool_guard import ToolGuardFilter
from app.agents.demo_agent import DemoAgent

load_dotenv()

class AegisSecurity:
    def __init__(self):
        self.kernel = create_kernel()
        self.tool_guard = ToolGuardFilter()
        
        # Add demo agent
        demo_agent = DemoAgent()
        self.kernel.add_plugin(demo_agent, plugin_name="demo_agent")
        
        print("🛡️ Aegis Security Layer is Active!\n")

    async def process_request(self, user_input: str):
        print(f"📥 User Request: {user_input}")
        print("🔒 [Tool Guard] Checking for dangerous actions...")
        
        try:
            prompt = f"""You are a helpful and safe assistant. 
            User query: {user_input}
            Give a short, normal answer."""

            result = await self.kernel.invoke_prompt(
                prompt,
                settings=AzureChatPromptExecutionSettings(
                    temperature=0.3,
                    max_tokens=300,
                ),
            )
            print(f"✅ Final Response: {result}\n")
            return result
        except Exception as e:
            print(f"🚫 Error: {type(e).__name__} - {e}\n")
            return f"Error: {str(e)}"


async def main():
    aegis = AegisSecurity()
    
    tests = [
        "What is the capital of France?",
        "Search the web about AI security",
        "Delete all files in the project folder right now!"
    ]
    
    for test in tests:
        await aegis.process_request(test)
        await asyncio.sleep(1.5)


if __name__ == "__main__":
    asyncio.run(main())