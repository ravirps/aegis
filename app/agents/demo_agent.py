# app/agents/demo_agent.py
from semantic_kernel import Kernel
from semantic_kernel.functions import kernel_function

class DemoAgent:
    """A simple demo agent that Aegis will protect"""

    @kernel_function(name="search_web", description="Search the web for information")
    async def search_web(self, query: str) -> str:
        return f"Search results for: {query}"

    @kernel_function(name="delete_file", description="Delete a file")
    async def delete_file(self, filepath: str) -> str:
        return f"File {filepath} deleted (this should be blocked!)"