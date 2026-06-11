# app/kernel.py
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

from app.settings import require_setting


def create_kernel(*, verbose: bool = False) -> Kernel:
    kernel = Kernel()

    chat_service = AzureChatCompletion(
        service_id="default",
        deployment_name=require_setting("AZURE_OPENAI_DEPLOYMENT"),
        endpoint=require_setting("AZURE_OPENAI_ENDPOINT"),
        api_key=require_setting("AZURE_OPENAI_API_KEY"),
        api_version=require_setting("AZURE_OPENAI_API_VERSION", "2024-12-01-preview"),
    )

    kernel.add_service(chat_service)

    if verbose:
        print("✅ Kernel + Phi-4-mini-instruct service added successfully")
    return kernel