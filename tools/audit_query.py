"""Query the Signet audit trail."""

import json
from typing import Any

from dify_plugin import Tool, ToolInvokeMessage

from provider.signet import get_agent


class AuditQueryTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> ToolInvokeMessage:
        agent = get_agent(self.runtime.credentials)

        since = tool_parameters.get("since", "24h") or "24h"
        tool_filter = tool_parameters.get("tool_filter")

        records = agent.audit_query(since=since, tool=tool_filter)

        results = []
        for record in records[-20:]:  # last 20
            r = record.receipt
            results.append({
                "tool": r.get("action", {}).get("tool", "?"),
                "signer": r.get("signer", {}).get("name", "?"),
                "timestamp": r.get("ts", "?"),
                "id": r.get("id", "?"),
            })

        return self.create_text_message(json.dumps({
            "total": len(records),
            "showing": len(results),
            "records": results,
        }, indent=2))
