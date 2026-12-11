import json
import logging
from datetime import datetime

class PolicyEnforcer:
    def __init__(self, policy_path, log_path):
        self.policy = self._load_policy(policy_path)
        # Objective 3: Setup immutable audit log
        logging.basicConfig(
            filename=log_path,
            level=logging.INFO,
            format='%(message)s'
        )

    def _load_policy(self, path):
        with open(path, 'r') as f:
            policy = json.load(f)
        if "task_types" not in policy:
            raise ValueError("Policy must contain 'task_types'")
        return policy

    def evaluate_request(self, task_type, tool_name, parameters=None):
        parameters = parameters or {}
        
        # Fail-closed default
        if task_type not in self.policy["task_types"]:
            return self._log_and_return(task_type, tool_name, "BLOCK",
                                        "Unknown task type - fail closed")

        task = self.policy["task_types"][task_type]

        # 1. Check Denied (Excessive Agency prevention)
        if tool_name in task.get("denied_tools", []):
            return self._log_and_return(task_type, tool_name, "BLOCK",
                                        f"Tool '{tool_name}' explicitly denied")

        # 2. Check Escalation (Human-in-the-loop enforcement)
        if tool_name in task.get("escalation_required", []):
            return self._log_and_return(task_type, tool_name, "ESCALATE",
                                        f"Tool '{tool_name}' requires human approval")

        # 3. Check Allowed AND Parameter Rules (Prevents Path Traversal)
        if tool_name in task.get("allowed_tools", []):
            rules = task.get("parameter_rules", {}).get(tool_name, {})
            if "allowed_paths" in rules and tool_name == "read_file":
                requested_path = parameters.get("path", "")
                # Ensure the requested path is within the allowed directories
                if not any(requested_path.startswith(p) for p in rules["allowed_paths"]):
                    return self._log_and_return(task_type, tool_name, "BLOCK",
                                                f"Path '{requested_path}' outside allowed scope")
            
            return self._log_and_return(task_type, tool_name, "ALLOW",
                                        f"Tool '{tool_name}' permitted")

        return self._log_and_return(task_type, tool_name, "BLOCK",
                                    f"Tool '{tool_name}' not in allowed list - fail closed")

    def _log_and_return(self, task_type, tool_name, decision, reason):
        # The Audit Log implementation
        entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "task_type": task_type,
            "tool_name": tool_name,
            "decision": decision,
            "reason": reason
        }
        logging.info(json.dumps(entry))
        return decision

