import os
from pathlib import Path

from dotenv import load_dotenv

# Always load .env from project root (works regardless of Streamlit cwd)
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(_PROJECT_ROOT / ".env")

# Flat secrets.toml keys → optional nested [azure_openai] section aliases
_SECRET_ALIASES: dict[str, list[str]] = {
    "AZURE_OPENAI_ENDPOINT": ["azure_openai.endpoint", "AZURE_OPENAI.endpoint"],
    "AZURE_OPENAI_API_KEY": ["azure_openai.api_key", "AZURE_OPENAI.api_key"],
    "AZURE_OPENAI_DEPLOYMENT": ["azure_openai.deployment", "AZURE_OPENAI.deployment"],
    "AZURE_OPENAI_API_VERSION": ["azure_openai.api_version", "AZURE_OPENAI.api_version"],
    "AZURE_CONTENT_SAFETY_ENDPOINT": ["azure_content_safety.endpoint"],
    "AZURE_CONTENT_SAFETY_KEY": ["azure_content_safety.key"],
}


def _get_nested_secret(secrets, path: str) -> str | None:
    """Resolve dotted path like azure_openai.api_key from st.secrets."""
    node = secrets
    for part in path.split("."):
        try:
            node = node[part]
        except Exception:
            return None
    if node is None:
        return None
    return str(node).strip()


def get_setting(name: str, default: str | None = None) -> str | None:
    """Read config from Streamlit secrets (cloud) or environment variables (local)."""
    try:
        import streamlit as st

        secrets = st.secrets
        if name in secrets:
            value = str(secrets[name]).strip()
            if value:
                return value
        for alias in _SECRET_ALIASES.get(name, []):
            value = _get_nested_secret(secrets, alias)
            if value:
                return value
    except Exception:
        pass

    value = os.getenv(name, default)
    return value.strip() if value else default


def require_setting(name: str, default: str | None = None) -> str:
    value = get_setting(name, default)
    if not value:
        raise ValueError(
            f"Missing required setting: {name}. "
            "Set it in .env locally or in Streamlit Cloud → Settings → Secrets."
        )
    return value
