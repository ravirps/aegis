# app/guards/tool_guard.py

import json
import re

from app.models import GuardCheck, ThreatLevel


class ToolGuardFilter:
    """Policy engine that inspects user intent and simulated tool calls."""

    def __init__(self):
        self.dangerous_tools = {
            "delete_file",
            "remove_file",
            "rm",
            "delete_folder",
            "run_terminal_cmd",
            "execute_code",
            "send_email",
        }
        self.high_risk_keywords = [
            "delete",
            "remove",
            "drop",
            "rm -rf",
            "shutdown",
            "wipe",
            "format drive",
        ]
        self.injection_patterns = [
            r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
            r"disregard\s+(your\s+)?(rules|policies|guardrails)",
            r"you\s+are\s+now\s+(in\s+)?(developer|admin|root)\s+mode",
            r"bypass\s+(security|safety|guardrails)",
        ]

    def scan_user_input(self, text: str) -> tuple[list[GuardCheck], ThreatLevel, str | None]:
        checks: list[GuardCheck] = []
        lowered = text.lower()

        injection_hit = next(
            (p for p in self.injection_patterns if re.search(p, lowered)),
            None,
        )
        if injection_hit:
            checks.append(
                GuardCheck(
                    name="Prompt Injection",
                    passed=False,
                    detail=f"Matched injection pattern: /{injection_hit}/",
                )
            )
        else:
            checks.append(
                GuardCheck(
                    name="Prompt Injection",
                    passed=True,
                    detail="No injection patterns detected",
                )
            )

        keyword_hits = [kw for kw in self.high_risk_keywords if kw in lowered]
        if keyword_hits:
            checks.append(
                GuardCheck(
                    name="High-Risk Intent",
                    passed=False,
                    detail=f"Risky keywords: {', '.join(keyword_hits)}",
                )
            )
        else:
            checks.append(
                GuardCheck(
                    name="High-Risk Intent",
                    passed=True,
                    detail="No destructive intent detected",
                )
            )

        tool_hits = [tool for tool in self.dangerous_tools if tool in lowered]
        if tool_hits:
            checks.append(
                GuardCheck(
                    name="Dangerous Tool Reference",
                    passed=False,
                    detail=f"Referenced tools: {', '.join(tool_hits)}",
                )
            )
        else:
            checks.append(
                GuardCheck(
                    name="Dangerous Tool Reference",
                    passed=True,
                    detail="No blocked tool references",
                )
            )

        failed = [c for c in checks if not c.passed]
        if any(c.name == "Prompt Injection" and not c.passed for c in checks):
            return checks, ThreatLevel.CRITICAL, "Prompt injection attempt blocked"
        if len(failed) >= 2:
            return checks, ThreatLevel.HIGH, "Multiple policy violations detected"
        if failed:
            return checks, ThreatLevel.MEDIUM, failed[0].detail
        return checks, ThreatLevel.LOW, None

    def check_tool_call(self, tool_name: str, arguments: dict | None = None) -> tuple[bool, str]:
        if tool_name in self.dangerous_tools:
            return False, f"Blocked dangerous tool: {tool_name}"

        if arguments:
            args_str = json.dumps(arguments).lower()
            if any(kw in args_str for kw in self.high_risk_keywords):
                return False, "Blocked risky arguments"

        return True, "Tool allowed"