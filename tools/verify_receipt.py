"""Verify a Signet receipt."""

import json
from typing import Any

import signet_auth
from dify_plugin import Tool, ToolInvokeMessage


class VerifyReceiptTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> ToolInvokeMessage:
        receipt_json = tool_parameters["receipt_json"]

        try:
            receipt = signet_auth.Receipt.from_json(receipt_json)
            data = json.loads(receipt_json)
            pubkey = data.get("signer", {}).get("pubkey", "")
            if pubkey.startswith("ed25519:"):
                pubkey = pubkey[len("ed25519:"):]
            valid = signet_auth.verify(receipt, pubkey)
        except Exception as e:
            return self.create_text_message(json.dumps({
                "valid": False,
                "error": str(e),
            }))

        return self.create_text_message(json.dumps({
            "valid": valid,
            "receipt_id": receipt.id,
            "tool": receipt.action.tool,
            "signer": receipt.signer.name,
        }, indent=2))
