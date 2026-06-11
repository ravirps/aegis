import os

from dotenv import load_dotenv

load_dotenv()


def get_setting(name: str, default: str | None = None) -> str | None:
    """Read config from Streamlit secrets (cloud) or environment variables (local)."""
    try:
        import streamlit as st

        if name in st.secrets:
            return str(st.secrets[name]).strip()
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
