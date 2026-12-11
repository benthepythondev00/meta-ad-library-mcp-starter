#!/usr/bin/env python3
"""Zero-dependency Python client for the Ad Radar Meta Ad Library MCP server."""
import json
import sys
import urllib.request

ENDPOINT = "https://whop-ad-radar.listingrail.com/mcp"


def rpc(method: str, params: dict | None = None, req_id: int = 1) -> dict:
    body = json.dumps({
        "jsonrpc": "2.0",
        "id": req_id,
        "method": method,
        "params": params or {},
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "meta-ad-library-mcp-starter/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    niche = sys.argv[1] if len(sys.argv) > 1 else "trading course"
    min_days = int(sys.argv[2]) if len(sys.argv) > 2 else 30

    niches_resp = rpc("tools/call", {"name": "list_niches", "arguments": {}}, req_id=1)
    niches_payload = json.loads(niches_resp["result"]["content"][0]["text"])
    print(f"Live niches tracked: {len(niches_payload.get('niches', []))}")

    ads_resp = rpc(
        "tools/call",
        {
            "name": "search_ads",
            "arguments": {"niche": niche, "min_days_running": min_days, "limit": 5},
        },
        req_id=2,
    )
    ads_payload = json.loads(ads_resp["result"]["content"][0]["text"])
    for ad in ads_payload.get("ads", []):
        print(f"- [{ad.get('days_running')}d] {ad.get('advertiser')}: {ad.get('hook', '')[:90]}")


if __name__ == "__main__":
    main()
