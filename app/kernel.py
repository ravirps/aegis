# app/kernel.py
import os
from dotenv import load_dotenv
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

load_dotenv()

def _env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        raise ValueError(f"Missing required environment variable: {name}")
    return value.strip()


def create_kernel(*, verbose: bool = False) -> Kernel:
    kernel = Kernel()

    chat_service = AzureChatCompletion(
        service_id="default",
        deployment_name=_env("AZURE_OPENAI_DEPLOYMENT"),
        endpoint=_env("AZURE_OPENAI_ENDPOINT"),
        api_key=_env("AZURE_OPENAI_API_KEY"),
        api_version=_env("AZURE_OPENAI_API_VERSION", "2024-12-01-preview"),
    )

    kernel.add_service(chat_service)

    if verbose:
        print("✅ Kernel + Phi-4-mini-instruct service added successfully")
    return kernel