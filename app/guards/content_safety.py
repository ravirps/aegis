from app.models import GuardCheck
from app.settings import get_setting

try:
    from azure.ai.contentsafety import ContentSafetyClient
    from azure.ai.contentsafety.models import AnalyzeTextOptions
    from azure.core.credentials import AzureKeyCredential

    _CONTENT_SAFETY_AVAILABLE = True
except ImportError:
    _CONTENT_SAFETY_AVAILABLE = False


class ContentSafetyGuard:
    """Optional Azure AI Content Safety integration."""

    def __init__(self) -> None:
        self.endpoint = get_setting("AZURE_CONTENT_SAFETY_ENDPOINT", "") or ""
        self.api_key = get_setting("AZURE_CONTENT_SAFETY_KEY", "") or ""
        self.enabled = bool(
            _CONTENT_SAFETY_AVAILABLE and self.endpoint and self.api_key
        )

    async def analyze(self, text: str) -> GuardCheck:
        if not self.enabled:
            return GuardCheck(
                name="Azure Content Safety",
                passed=True,
                detail="Skipped (set AZURE_CONTENT_SAFETY_ENDPOINT and AZURE_CONTENT_SAFETY_KEY to enable)",
            )

        try:
            client = ContentSafetyClient(
                self.endpoint,
                AzureKeyCredential(self.api_key),
            )
            response = client.analyze_text(AnalyzeTextOptions(text=text))
            flagged = [
                cat.category.value
                for cat in response.categories_analysis
                if cat.severity is not None and cat.severity >= 4
            ]
            if flagged:
                return GuardCheck(
                    name="Azure Content Safety",
                    passed=False,
                    detail=f"High-severity content detected: {', '.join(flagged)}",
                )
            return GuardCheck(
                name="Azure Content Safety",
                passed=True,
                detail="No high-severity harmful content detected",
            )
        except Exception as exc:
            return GuardCheck(
                name="Azure Content Safety",
                passed=True,
                detail=f"Check skipped due to service error: {exc}",
            )
