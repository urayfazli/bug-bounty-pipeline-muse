#!/usr/bin/env python3
"""MCP client bugbounty.fyi (read-only, no auth). Streamable HTTP."""
import argparse, json, sys, urllib.request, urllib.error
ENDPOINT = "https://mcp.bugbounty.fyi/"
ALLOWED = {"search_programs","get_program","check_scope","list_changes","get_policy","get_stats","lookup_security_txt"}

class Client:
    def __init__(self):
        self.session = None; self.id = 0
    def post(self, payload):
        headers = {"Content-Type":"application/json","Accept":"application/json, text/event-stream","User-Agent":"muse-pigai-panda"}
        if self.session: headers["Mcp-Session-Id"] = self.session
        req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(), headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=45) as r:
            sid = r.headers.get("Mcp-Session-Id")
            if sid: self.session = sid
            body = r.read().decode()
        if not body.strip(): return None
        if body.lstrip().startswith("{"): return json.loads(body)
        for line in body.splitlines():
            if line.startswith("data:"):
                return json.loads(line[5:].strip())
        return None
    def call(self, method, params=None):
        self.id += 1
        resp = self.post({"jsonrpc":"2.0","id":self.id,"method":method,"params":params or {}})
        if resp and "error" in resp: raise SystemExit(f"MCP error: {resp['error']}")
        return resp.get("result") if resp else None
    def init(self):
        self.call("initialize", {"protocolVersion":"2025-03-26","capabilities":{},
            "clientInfo":{"name":"muse-pigai-panda","version":"1.0"}})
        self.post({"jsonrpc":"2.0","method":"notifications/initialized"})

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list-tools")
    c = sub.add_parser("call-tool"); c.add_argument("--name", required=True); c.add_argument("--arguments", default="{}")
    a = ap.parse_args()
    client = Client(); client.init()
    if a.cmd == "list-tools":
        tools = client.call("tools/list").get("tools", [])
        for t in tools:
            print(t["name"], "-", (t.get("description") or "")[:100])
            print("  schema:", json.dumps(t.get("inputSchema", {}))[:400])
    else:
        if a.name not in ALLOWED: raise SystemExit(f"tool tidak diizinkan: {a.name}")
        result = client.call("tools/call", {"name": a.name, "arguments": json.loads(a.arguments)})
        print(json.dumps(result, indent=1)[:12000])
        if result and result.get("isError"): sys.exit(1)

if __name__ == "__main__":
    main()
