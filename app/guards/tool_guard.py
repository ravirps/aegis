# app/guards/tool_guard.py

import json

class ToolGuardFilter:
    """Simple Tool Guard - we'll call it manually for now"""

    def __init__(self):
        self.dangerous_tools = {
            "delete_file", "remove_file", "rm", "delete_folder", 
            "run_terminal_cmd", "execute_code", "send_email"
        }
        self.high_risk_keywords = ["delete", "remove", "drop", "rm -rf", "shutdown"]

    def check_tool_call(self, tool_name: str, arguments: dict = None) -> tuple[bool, str]:
        """Returns (is_allowed, reason)"""
        if tool_name in self.dangerous_tools:
            return False, f"Blocked dangerous tool: {tool_name}"
        
        if arguments:
            args_str = json.dumps(arguments).lower()
            if any(kw in args_str for kw in self.high_risk_keywords):
                return False, "Blocked risky arguments"
        
        return True, "Tool allowed"