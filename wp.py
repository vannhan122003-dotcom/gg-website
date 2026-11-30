#!/usr/bin/env python3
"""WordPress REST helper for ggacademy.edu.vn using the Application Password in Keychain.
Usage: python3 ~/bin/ggweb/wp.py GET users/me   |  wp.py POST posts '{"title":"x"}'"""
import base64, json, os, subprocess, sys, urllib.request
SITE = "https://ggacademy.edu.vn/wp-json/"
def _auth():
    # Cloud runs: WP_USER / WP_APP_PASSWORD environment variables. Mac: Keychain.
    if os.environ.get("WP_APP_PASSWORD"):
        return "Basic " + base64.b64encode((os.environ.get("WP_USER", "Hoang Linh") + ":" + os.environ["WP_APP_PASSWORD"]).encode()).decode()
    pw = subprocess.run(["security", "find-internet-password", "-s", "ggacademy.edu.vn", "-p", "wp-json", "-a", "Hoang Linh", "-w"],
                        capture_output=True, text=True).stdout.strip()
    return "Basic " + base64.b64encode(("Hoang Linh:" + pw).encode()).decode()
def call(method, path, body=None):
    url = path if path.startswith("http") else SITE + ("wp/v2/" + path if not path.startswith(("wp/", "rankmath", "contact-form", "litespeed", "elementor", "popup")) else path)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Authorization": _auth(), "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read() or b"null"), dict(r.headers)
if __name__ == "__main__":
    m, p = sys.argv[1], sys.argv[2]
    b = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
    out, h = call(m, p, b)
    print(json.dumps(out, ensure_ascii=False, indent=1)[:4000])
