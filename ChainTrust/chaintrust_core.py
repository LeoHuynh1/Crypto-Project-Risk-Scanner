import re
from datetime import datetime, timezone

ALLOWED_CHAINS = {"1": "Ethereum", "56": "BNB Smart Chain", "8453": "Base", "11155111": "Sepolia"}

def validate_request(chain_id, address):
    chain_id, address = str(chain_id or ""), str(address or "").strip()
    if chain_id not in ALLOWED_CHAINS:
        return False, "Unsupported network selection."
    if not re.fullmatch(r"0x[a-fA-F0-9]{40}", address):
        return False, "Enter a valid EVM address."
    return True, None

def parse_explorer_payload(payload, chain_id, address, retrieved_at=None):
    if not isinstance(payload, dict):
        return {"ok": False, "error": "Invalid explorer response."}
    rows = payload.get("result")
    if payload.get("status") != "1" or not isinstance(rows, list) or not rows or not isinstance(rows[0], dict):
        return {"ok": False, "error": "Explorer returned no contract source record."}
    item = rows[0]
    return {
        "ok": True, "chain_id": str(chain_id), "network": ALLOWED_CHAINS.get(str(chain_id), "Unknown"),
        "address": address, "retrieved_at": retrieved_at or datetime.now(timezone.utc).isoformat(),
        "source_reported_verified": bool(str(item.get("SourceCode") or "").strip()),
        "contract_name": item.get("ContractName") or None,
        "compiler_version": item.get("CompilerVersion") or None,
        "proxy_flag": item.get("Proxy") or None,
        "implementation": item.get("Implementation") or None,
        "explorer": "Etherscan API V2"
    }
