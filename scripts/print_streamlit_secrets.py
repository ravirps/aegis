#!/usr/bin/env python3
"""Print a Streamlit Cloud secrets block from your local .env (copy-paste into Cloud UI)."""

from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

KEYS = [
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_DEPLOYMENT",
    "AZURE_OPENAI_API_VERSION",
    "AZURE_CONTENT_SAFETY_ENDPOINT",
    "AZURE_CONTENT_SAFETY_KEY",
]

print("# Paste this into Streamlit Cloud → App settings → Secrets\n")
missing = []
for key in KEYS:
    import os

    value = os.getenv(key, "").strip()
    if value:
        escaped = value.replace('"', '\\"')
        print(f'{key} = "{escaped}"')
    elif key.startswith("AZURE_OPENAI"):
        missing.append(key)

if missing:
    print(f"\n# WARNING: missing in .env: {', '.join(missing)}", flush=True)
else:
    print("\n# All required Azure OpenAI keys found in .env", flush=True)
