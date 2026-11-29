"""MacroDroid 공식 매크로 빌더 MCP(https://remote.macrodroid.com/mcp) 호출기.
usage: python md_mcp.py <tool> [args.json] [out.txt]
"""
import json
import sys
import urllib.request

URL = "https://remote.macrodroid.com/mcp"


def call(tool, args):
    body = json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                       "params": {"name": tool, "arguments": args}}).encode("utf-8")
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "User-Agent": "mcp-client"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read().decode("utf-8")
    if raw.startswith("event:") or "\ndata:" in raw or raw.startswith("data:"):
        raw = "".join(l[5:] for l in raw.splitlines() if l.startswith("data:"))
    d = json.loads(raw)
    if "error" in d:
        return "ERROR " + json.dumps(d["error"], ensure_ascii=False)
    return "\n".join(c.get("text", "") for c in d["result"]["content"])


if __name__ == "__main__":
    tool = sys.argv[1]
    args = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 and sys.argv[2] != "-" else {}
    if len(sys.argv) > 3:
        args = {**args}
    out = call(tool, args)
    if len(sys.argv) > 3:
        open(sys.argv[3], "w", encoding="utf-8").write(out)
        print(f"{len(out)} chars -> {sys.argv[3]}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(out)
