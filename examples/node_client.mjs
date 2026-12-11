#!/usr/bin/env node
// Zero-dependency Node.js (18+) client for the Ad Radar Meta Ad Library MCP server.
const ENDPOINT = "https://whop-ad-radar.listingrail.com/mcp";

async function rpc(method, params = {}, id = 1) {
  const res = await fetch(ENDPOINT, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json, text/event-stream",
    },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

const niche = process.argv[2] || "trading course";
const minDays = Number(process.argv[3] || 30);

const resp = await rpc("tools/call", {
  name: "top_advertisers",
  arguments: { niche, min_days_running: minDays, limit: 5 },
});
const data = JSON.parse(resp.result.content[0].text);
console.log(`Top advertisers in "${niche}" (${minDays}+ days running):`);
for (const row of data.advertisers || []) {
  console.log(`- ${row.advertiser}: ${row.active_ads} active ads (max ${row.longest_running_days}d)`);
}
