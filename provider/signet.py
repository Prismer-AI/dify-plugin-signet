"""Signet provider: manages agent identity."""

import signet_auth


def get_agent(credentials: dict) -> signet_auth.SigningAgent:
    """Get or create a SigningAgent from provider credentials."""
    key_name = credentials.get("signet_key_name", "").strip() or "dify-agent"
    try:
        return signet_auth.SigningAgent(key_name)
    except signet_auth.KeyNotFoundError:
        return signet_auth.SigningAgent.create(key_name, owner="dify")
