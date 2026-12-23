#!/usr/bin/env python3
"""直播源健康检测：检查 live.txt 中所有地址可用性，并生成 live_status.json 报告（仅用标准库）。"""
import json
import os
import ssl
import sys
import urllib.request
from datetime import datetime, timezone

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

# Windows 控制台默认 GBK，统一用 UTF-8 输出，避免 emoji 导致编码错误。
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def check_url(url, timeout=12):
    try:
        req = urllib.request.Request(url, headers=UA)
        ctx = ssl._create_unverified_context()
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            body = r.read(200)
            ok = r.status == 200 and (b"#EXT" in body or b"m3u8" in body.lower() or b"mpd" in body)
            return ok, r.status
    except urllib.error.HTTPError as e:
        return False, e.code
    except Exception:
        return False, None


def iter_channels(path):
    """逐行解析 TVBox TXT：分组名,#genre# / 频道名,地址1#地址2"""
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(",", 1)
            if len(parts) != 2:
                continue
            name, urls = parts[0].strip(), parts[1].strip()
            if urls == "#genre#":
                continue
            for url in urls.split("#"):
                url = url.strip()
                if url:
                    yield name, url


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    live_path = os.path.join(root, "live.txt")
    report = {"checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "channels": []}
    good = 0
    total = 0
    for name, url in iter_channels(live_path):
        ok, code = check_url(url)
        total += 1
        good += 1 if ok else 0
        report["channels"].append({"name": name, "ok": ok, "status": code, "url": url})
        print(f"{'✅' if ok else '❌'} {name} ({code})")
    report["available"] = good
    report["total"] = total
    print(f"\n可用 {good}/{total}")
    out = os.path.join(root, "live_status.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write("\n")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(f"### 直播源检测：{good}/{total} 可用\n\n")
            for c in report["channels"]:
                f.write(f"- {'✅' if c['ok'] else '❌'} {c['name']} ({c['status']})\n")
    return 0 if good > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
