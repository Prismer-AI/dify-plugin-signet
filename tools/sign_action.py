"""Sign an agent action with Ed25519."""

import json
from typing import Any

from dify_plugin import Tool, ToolInvokeMessage

from provider.signet import get_agent


class SignActionTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> ToolInvokeMessage:
        agent = get_agent(self.runtime.credentials)

        tool_name = tool_parameters["tool_name"]
        params_json = tool_parameters.get("params_json", "{}")

        try:
            params = json.loads(params_json) if params_json else {}
        except json.JSONDecodeError:
            params = {"raw": params_json}

        receipt = agent.sign(tool_name, params=params)

        return self.create_text_message(
            json.dumps({
                "receipt_id": receipt.id,
                "tool": receipt.action.tool,
                "signer": receipt.signer.name,
                "timestamp": receipt.ts,
                "signature": receipt.sig[:40] + "...",
                "verified": agent.verify(receipt),
            }, indent=2)
        )
