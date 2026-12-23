#!/usr/bin/env python3
"""
Banner Editor Server — local web server.
Mở trình duyệt → sửa banner config → Save ghi thẳng vào file → Generate CSV.

Cách dùng:
    python3 scripts/banner/server.py
    → Tự mở http://localhost:5111 trên trình duyệt
"""

import http.server
import json
import os
import sys
import webbrowser
import urllib.parse

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "data")
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "output")
BANNERS_PATH = os.path.join(DATA_DIR, "banners.json")
CAMPAIGNS_DIR = os.path.join(DATA_DIR, "campaigns")
EDITOR_PATH = os.path.join(SCRIPT_DIR, "editor.html")

PORT = 5111


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def list_campaigns():
    files = sorted(f for f in os.listdir(CAMPAIGNS_DIR) if f.endswith(".json"))
    return files


def build_editor_html(campaign_file):
    """Inject JSON data vào editor template."""
    banners = load_json(BANNERS_PATH)
    campaign_path = os.path.join(CAMPAIGNS_DIR, campaign_file)
    campaign = load_json(campaign_path)

    with open(EDITOR_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    html = html.replace("__BANNERS_JSON__", json.dumps(banners, ensure_ascii=False))
    html = html.replace("__CAMPAIGN_JSON__", json.dumps(campaign, ensure_ascii=False))
    # Inject server mode flag + campaign filename
    html = html.replace("</body>", f"""
<script>
window.SERVER_MODE = true;
window.CAMPAIGN_FILE = "{campaign_file}";
</script>
</body>""")
    return html


def build_picker_html():
    """Trang chọn campaign."""
    campaigns = list_campaigns()
    items = "".join(
        f'<div class="camp-row">'
        f'<a href="/editor?campaign={c}" class="camp">'
        f'<span class="name">{c.replace(".json","")}</span>'
        f'<span class="arrow">→</span></a>'
        f'<button class="del-btn" onclick="delCamp(\'{c}\')">✕</button>'
        f'</div>'
        for c in campaigns
    )
    return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Banner Editor</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@600;800&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Inter',sans-serif;background:#0a0a0a;color:#f0f0f0;display:flex;justify-content:center;align-items:center;min-height:100vh}}
.box{{max-width:560px;width:100%;padding:40px}}
h1{{font-size:28px;font-weight:800;margin-bottom:8px}}
p{{color:#999;font-size:14px;margin-bottom:24px}}
.camp-row{{display:flex;gap:6px;margin-bottom:8px;align-items:stretch}}
.camp{{flex:1;display:flex;justify-content:space-between;align-items:center;padding:16px 20px;background:#161616;border:1px solid #333;border-radius:10px;text-decoration:none;color:#f0f0f0;transition:all .15s}}
.camp:hover{{border-color:#3b82f6;background:#1e1e1e;transform:translateX(4px)}}
.name{{font-size:15px;font-weight:800;font-family:'SF Mono','Fira Code',monospace}}
.arrow{{color:#3b82f6;font-size:18px;font-weight:800}}
.del-btn{{background:#1e1e1e;border:1px solid #333;border-radius:10px;color:#666;font-size:14px;width:44px;cursor:pointer;transition:all .15s;font-weight:700}}
.del-btn:hover{{background:#2a1515;border-color:#ef4444;color:#ef4444}}
.new-btn{{display:block;width:100%;padding:16px;background:none;border:2px dashed #333;border-radius:10px;color:#999;font-size:15px;font-weight:800;cursor:pointer;transition:all .15s;font-family:inherit;margin-top:16px}}
.new-btn:hover{{border-color:#22c55e;color:#22c55e;background:rgba(34,197,94,.06)}}
</style></head><body>
<div class="box">
<h1>Banner Editor</h1>
<p>Chọn campaign để chỉnh sửa</p>
{items}
<button class="new-btn" onclick="newCamp()">+ Tạo campaign mới</button>
</div>
<script>
async function delCamp(f){{
  if(!confirm('Xóa campaign "'+f.replace('.json','')+'"?'))return;
  await fetch('/api/delete-campaign',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{filename:f}})}});
  location.reload();
}}
async function newCamp(){{
  const name=prompt('Tên campaign mới (VD: daily_summer_sale):');
  if(!name||!name.trim())return;
  const clean=name.trim().replace(/\\s+/g,'_').replace(/[^a-zA-Z0-9_-]/g,'');
  const filename=clean+'.json';
  // Copy từ campaign gần nhất
  const res=await fetch('/api/clone-latest',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{new_name:clean,new_filename:filename}})}});
  const r=await res.json();
  if(r.ok) location.href='/editor?campaign='+filename;
  else alert(r.error||'Lỗi');
}}
</script>
</body></html>"""


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        # Compact log
        print(f"  {args[0]}" if args else "")

    def _json_response(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

    def _html_response(self, html):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        params = urllib.parse.parse_qs(parsed.query)

        if parsed.path == "/" or parsed.path == "":
            self._html_response(build_picker_html())

        elif parsed.path == "/editor":
            campaign = params.get("campaign", [None])[0]
            if not campaign:
                campaigns = list_campaigns()
                campaign = campaigns[0] if campaigns else None
            if not campaign:
                self._json_response({"error": "No campaigns found"}, 404)
                return
            self._html_response(build_editor_html(campaign))

        elif parsed.path == "/api/campaigns":
            self._json_response({"campaigns": list_campaigns()})

        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length)) if length else {}

        if self.path == "/api/save-banners":
            save_json(BANNERS_PATH, body.get("data", {}))
            print(f"  Saved: banners.json")
            self._json_response({"ok": True, "file": "banners.json"})

        elif self.path == "/api/save-campaign":
            filename = body.get("filename", "untitled.json")
            if not filename.endswith(".json"):
                filename += ".json"
            # Sanitize
            filename = filename.replace("/", "_").replace("\\", "_")
            save_json(os.path.join(CAMPAIGNS_DIR, filename), body.get("data", {}))
            print(f"  Saved: campaigns/{filename}")
            self._json_response({"ok": True, "file": filename})

        elif self.path == "/api/clone-latest":
            new_name = body.get("new_name", "untitled")
            new_filename = body.get("new_filename", new_name + ".json")
            if not new_filename.endswith(".json"):
                new_filename += ".json"
            # Tìm campaign mới nhất (theo modified time)
            campaigns = list_campaigns()
            if not campaigns:
                self._json_response({"error": "Không có campaign nào để copy"}, 400)
                return
            latest = max(campaigns, key=lambda f: os.path.getmtime(os.path.join(CAMPAIGNS_DIR, f)))
            data = load_json(os.path.join(CAMPAIGNS_DIR, latest))
            # Đổi tên campaign, giữ nguyên mọi thứ khác
            data["campaign_name"] = new_name
            save_json(os.path.join(CAMPAIGNS_DIR, new_filename), data)
            print(f"  Cloned: {latest} → {new_filename}")
            self._json_response({"ok": True, "file": new_filename, "cloned_from": latest})

        elif self.path == "/api/delete-campaign":
            filename = body.get("filename", "")
            if not filename.endswith(".json"):
                filename += ".json"
            filepath = os.path.join(CAMPAIGNS_DIR, filename)
            if os.path.exists(filepath):
                os.remove(filepath)
                print(f"  Deleted: campaigns/{filename}")
                self._json_response({"ok": True, "file": filename})
            else:
                self._json_response({"error": "Not found"}, 404)

        elif self.path == "/api/generate-csv":
            # Import generate logic
            sys.path.insert(0, SCRIPT_DIR)
            from generate import BannerGenerator
            campaign_file = body.get("filename", "")
            campaign_path = os.path.join(CAMPAIGNS_DIR, campaign_file)
            if not os.path.exists(campaign_path):
                self._json_response({"error": f"Campaign not found: {campaign_file}"}, 404)
                return
            gen = BannerGenerator(BANNERS_PATH, campaign_path)
            campaign_data = load_json(campaign_path)
            name = campaign_data.get("campaign_name", "output").replace(" ", "_")
            output_path = os.path.join(OUTPUT_DIR, f"{name}.csv")
            gen.generate(output_path)
            print(f"  Generated: {output_path}")
            self._json_response({"ok": True, "csv": output_path, "name": f"{name}.csv"})

        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    server = http.server.HTTPServer(("localhost", PORT), Handler)
    url = f"http://localhost:{PORT}"
    print(f"Banner Editor Server")
    print(f"  URL: {url}")
    print(f"  Data: {DATA_DIR}")
    print(f"  Ctrl+C để tắt")
    print()
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer đã tắt.")
        server.server_close()


if __name__ == "__main__":
    main()
