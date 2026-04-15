# Signet Dify Plugin

Cryptographic action receipts for Dify agent workflows. Sign every tool call with Ed25519, verify offline, maintain a tamper-evident audit trail.

**No API key. No SaaS. Runs entirely local.**

## Tools

### Sign Action
Signs an agent action with Ed25519. Returns a receipt with signature, ID, and timestamp. The receipt is appended to a hash-chained local audit log.

### Verify Receipt
Verifies a receipt's Ed25519 signature. Works offline — no network needed.

### Audit Query
Queries the local audit trail. Filter by time range or tool name. Shows recent signed actions with signer identity and timestamps.

## Setup

1. Install the plugin in Dify
2. Optionally set a Key Name (default: `dify-agent`)
3. That's it — no API keys, no accounts

The plugin auto-creates an Ed25519 identity on first use.

## How It Differs from SaaS Signing

| | Signet (this plugin) | SaaS signing services |
|---|---|---|
| API key required | No | Yes |
| Data leaves your infrastructure | No | Yes |
| Offline verification | Yes | No |
| Signing key custody | You hold it | Provider holds it |
| Network dependency | None | Required |

## Links

- [Signet](https://github.com/Prismer-AI/signet) — Cryptographic action receipts for AI agents
- [PyPI: signet-auth](https://pypi.org/project/signet-auth/)
- [Compliance Mapping](https://github.com/Prismer-AI/signet/blob/main/docs/COMPLIANCE.md) — SOC 2, ISO 27001, EU AI Act
