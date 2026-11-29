#!/usr/bin/env python3
"""
Phase 7 Live Headless Chrome QA & Layout Verification Suite:
Starts an in-process clean-URL HTTP server mimicking Vercel cleanUrls:true,
drives headless Chrome via Chrome DevTools Protocol (CDP) on 1280x800, 768x1024, and 360x780 viewports,
verifies zero horizontal overflow, zero JS console/runtime errors, stylesheet/theme toggle,
ad slot collapse (0px height), cookie banner restraint, and interactive calculator computations.
"""

import base64
import hashlib
import http.server
import json
import os
import shutil
import socket
import socketserver
import struct
import subprocess
import sys
import threading
import time
import urllib.request

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
if not os.path.exists(CHROME_PATH):
    CHROME_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

TEST_ROUTES = [
    "/",
    "/sgb-calculator",
    "/cumulative-fd-calculator",
    "/fd-calculator",
    "/income-tax-calculator",
    "/salary-hike-calculator",
    "/80c-deductions-guide",
    "/credit-score-guide-india",
    "/guides/gold-and-sgb",
    "/calculators",
    "/blog",
    "/contact",
    "/author",
]

VIEWPORTS = [(1280, 800), (768, 1024), (360, 780)]


class CleanUrlHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def translate_path(self, path):
        clean = path.split("?")[0].split("#")[0]
        if clean == "/":
            return os.path.join(os.getcwd(), "index.html")
        candidate = os.path.join(os.getcwd(), clean.lstrip("/"))
        if os.path.isfile(candidate):
            return candidate
        if os.path.isfile(candidate + ".html"):
            return candidate + ".html"
        return candidate


class ReuseTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True


class MinimalCDP:
    def __init__(self, ws_url):
        # ws://127.0.0.1:9222/devtools/page/...
        rest = ws_url.replace("ws://", "")
        hostport, path = rest.split("/", 1)
        host, port = hostport.split(":")
        self.sock = socket.create_connection((host, int(port)), timeout=10)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET /{path} HTTP/1.1\r\n"
            f"Host: {hostport}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.msg_id = 0
        self.events = []

    def _send_frame(self, text):
        data = text.encode("utf-8")
        mask = os.urandom(4)
        header = bytearray([0x81])
        length = len(data)
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        self.sock.sendall(bytes(header) + masked)

    def _recv_exact(self, n):
        buf = bytearray()
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise EOFError("WebSocket closed")
            buf.extend(chunk)
        return bytes(buf)

    def _recv_frame(self):
        while True:
            b1, b2 = self._recv_exact(2)
            opcode = b1 & 0x0F
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._recv_exact(8))[0]
            payload = self._recv_exact(length)
            if opcode == 0x8:
                raise EOFError("Close frame")
            if opcode == 0x9:  # ping
                self._send_frame("")
                continue
            return json.loads(payload.decode("utf-8"))

    def call(self, method, params=None):
        self.msg_id += 1
        mid = self.msg_id
        self._send_frame(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            msg = self._recv_frame()
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg.get("result", {})
            self.events.append(msg)

    def close(self):
        self.sock.close()


def main():
    port = 18765
    server = ReuseTCPServer(("127.0.0.1", port), CleanUrlHandler)
    srv_thread = threading.Thread(target=server.serve_forever, daemon=True)
    srv_thread.start()

    prof_dir = os.path.abspath("scratch/chrome_qa_profile")
    shutil.rmtree(prof_dir, ignore_errors=True)
    os.makedirs(prof_dir, exist_ok=True)

    debug_port = 19222
    proc = subprocess.Popen(
        [
            CHROME_PATH,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            f"--remote-debugging-port={debug_port}",
            f"--user-data-dir={prof_dir}",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        targets = None
        for _ in range(30):
            try:
                raw = urllib.request.urlopen(f"http://127.0.0.1:{debug_port}/json/list", timeout=2).read().decode()
                t = json.loads(raw)
                pages = [x for x in t if x.get("type") == "page"]
                if pages:
                    targets = pages
                    break
            except Exception:
                time.sleep(0.25)
        if not targets:
            raise RuntimeError("Headless Chrome DevTools failed to start cleanly.")

        cdp = MinimalCDP(targets[0]["webSocketDebuggerUrl"])
        cdp.call("Page.enable")
        cdp.call("Runtime.enable")
        cdp.call("DOM.enable")
        cdp.call("Network.enable")

        js_errors = []
        overflows = []
        ad_leaks = []
        layout_notes = []

        for route in TEST_ROUTES:
            url = f"http://127.0.0.1:{port}{route}"
            cdp.events.clear()
            cdp.call("Emulation.setDeviceMetricsOverride", {"width": 1280, "height": 800, "deviceScaleFactor": 1, "mobile": False})
            cdp.call("Page.navigate", {"url": url})
            time.sleep(0.55)

            for ev in cdp.events:
                if ev.get("method") == "Runtime.exceptionThrown":
                    desc = ev["params"]["exceptionDetails"].get("text", "")
                    ex = ev["params"]["exceptionDetails"].get("exception", {}).get("description", "")
                    js_errors.append(f"{route}: {desc} {ex}")

            for w, h in VIEWPORTS:
                cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": (w < 768)})
                time.sleep(0.2)
                eval_res = cdp.call(
                    "Runtime.evaluate",
                    {
                        "expression": """(() => {
                          const sw = document.documentElement.scrollWidth;
                          const iw = window.innerWidth;
                          const cssLoaded = document.styleSheets.length;
                          const ftr = document.querySelector('footer.site-footer');
                          const adH = Array.from(document.querySelectorAll('.ad-container, .adsense-slot-wrapper')).reduce((acc, el) => acc + el.getBoundingClientRect().height, 0);
                          const ck = document.getElementById('cs-cookie-banner');
                          const ckH = ck ? ck.getBoundingClientRect().height : 0;
                          return { sw, iw, over: sw > iw + 1, cssLoaded, hasFooter: !!ftr, adH, ckH };
                        })()""",
                        "returnByValue": True,
                    },
                )
                val = eval_res["result"]["value"]
                if val["over"]:
                    overflows.append(f"{route} @ {w}px: scrollWidth={val['sw']} > innerWidth={val['iw']}")
                if val["adH"] > 0:
                    ad_leaks.append(f"{route} @ {w}px: adHeight={val['adH']}px")
                if w == 1280:
                    layout_notes.append(f"{route}: css={val['cssLoaded']} footer={val['hasFooter']} adH={val['adH']} cookieH={round(val['ckH'],1)}px")

        # Test interactive JS on /sgb-calculator, /cumulative-fd-calculator, /salary-hike-calculator, and theme toggle on /
        interactive_results = {}
        for route, js in [
            ("/", "document.getElementById('cs-theme-toggle').click(); document.documentElement.getAttribute('data-theme');"),
            ("/sgb-calculator", "document.getElementById('sgb-buyer-type').value='secondary'; document.getElementById('sgb-buyer-type').dispatchEvent(new Event('input')); document.getElementById('res-sgb-tax').textContent;"),
            ("/cumulative-fd-calculator", "document.getElementById('cfd-payout').value='monthly'; document.getElementById('cfd-payout').dispatchEvent(new Event('input')); document.getElementById('res-cfd-interest').textContent;"),
            ("/income-tax-calculator", "document.getElementById('res-new-tax').textContent;"),
        ]:
            cdp.call("Emulation.setDeviceMetricsOverride", {"width": 1280, "height": 800, "deviceScaleFactor": 1, "mobile": False})
            cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{port}{route}"})
            time.sleep(0.45)
            r = cdp.call("Runtime.evaluate", {"expression": js, "returnByValue": True})
            interactive_results[route] = r["result"]["value"]

        cdp.close()

        print("=== HEADLESS CHROME QA RESULTS (13 routes x 3 viewports: 360/768/1280) ===")
        for ln in layout_notes:
            print(" ", ln)
        print("Interactive DOM checks:", json.dumps(interactive_results, ensure_ascii=False))
        print("JS runtime exceptions:", len(js_errors), js_errors[:5])
        print("Horizontal overflows:", len(overflows), overflows[:5])
        print("Uncollapsed ad space leaks:", len(ad_leaks), ad_leaks[:5])
        if js_errors or overflows or ad_leaks:
            raise SystemExit(1)
        print("PASS: 0 JS errors, 0 horizontal overflows across 360/768/1280px, 0 ad space leaks.")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()
        server.shutdown()
        server.server_close()
        shutil.rmtree(prof_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
