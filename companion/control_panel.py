#!/usr/bin/env python3
"""GD Stream companion control panel (local prototype).

This app provides a separate desktop window and loopback-only JSON control API.
It does not encode or transmit media by itself; the Geode mod must connect to
this API and a working Encoder API backend before Start/Stop controls can stream.
"""
from __future__ import annotations

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from tkinter import END, StringVar, Tk, ttk
from urllib.parse import urlparse

HOST = "127.0.0.1"
PORT = 47821


class State:
    def __init__(self):
        self.lock = threading.Lock()
        self.connected = False
        self.streaming = False
        self.message = "Waiting for GD Stream mod"
        self.updated = time.time()
        self.config = {
            "server_url": "rtmps://live.example.com/app",
            "width": 1280,
            "height": 720,
            "fps": 60,
            "bitrate": 4500000,
        }
        self.command = "stop"

    def snapshot(self):
        with self.lock:
            return {
                "connected": self.connected,
                "streaming": self.streaming,
                "message": self.message,
                "updated": self.updated,
                "config": dict(self.config),
                "command": self.command,
            }


STATE = State()


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Access-Control-Allow-Origin", "http://127.0.0.1")
        self.end_headers()
        self.wfile.write(raw)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "http://127.0.0.1")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        if urlparse(self.path).path == "/api/v1/status":
            self._send(200, STATE.snapshot())
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if urlparse(self.path).path != "/api/v1/command":
            self._send(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length > 16384:
                raise ValueError("request too large")
            data = json.loads(self.rfile.read(length) or b"{}")
            command = data.get("command")
            if command not in ("start", "stop", "update"):
                raise ValueError("command must be start, stop, or update")
            with STATE.lock:
                if command in ("start", "stop"):
                    STATE.command = command
                    STATE.message = f"{command.title()} requested by companion panel"
                if command == "update":
                    cfg = data.get("config", {})
                    for key in ("server_url", "width", "height", "fps", "bitrate"):
                        if key in cfg:
                            STATE.config[key] = cfg[key]
                    STATE.message = "Configuration updated"
                STATE.updated = time.time()
            self._send(200, {"ok": True, "state": STATE.snapshot()})
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            self._send(400, {"error": str(exc)})

    def log_message(self, *_args):
        pass


def run_server():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    server.serve_forever()


class Panel:
    def __init__(self, root):
        self.root = root
        root.title("GD Stream Control")
        root.geometry("560x520")
        root.minsize(500, 460)
        self.status = StringVar(value="Bridge waiting — streaming unavailable")
        self.url = StringVar(value=STATE.config["server_url"])
        self.width = StringVar(value=str(STATE.config["width"]))
        self.height = StringVar(value=str(STATE.config["height"]))
        self.fps = StringVar(value=str(STATE.config["fps"]))
        self.bitrate = StringVar(value=str(STATE.config["bitrate"]))

        outer = ttk.Frame(root, padding=16)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="GD Stream", font=("TkDefaultFont", 20, "bold")).pack(anchor="w")
        ttk.Label(outer, text="Companion control panel • local connection only").pack(anchor="w", pady=(0, 14))

        status_box = ttk.LabelFrame(outer, text="Connection", padding=10)
        status_box.pack(fill="x", pady=(0, 12))
        ttk.Label(status_box, textvariable=self.status, wraplength=480).pack(anchor="w")
        ttk.Label(status_box, text=f"Local API: http://{HOST}:{PORT}/api/v1").pack(anchor="w", pady=(5, 0))

        settings = ttk.LabelFrame(outer, text="Stream settings", padding=10)
        settings.pack(fill="x", pady=(0, 12))
        self._field(settings, "RTMP / RTMPS ingest URL", self.url, 0)
        self._field(settings, "Width", self.width, 1)
        self._field(settings, "Height", self.height, 2)
        self._field(settings, "FPS", self.fps, 3)
        self._field(settings, "Video bitrate (bps)", self.bitrate, 4)

        buttons = ttk.Frame(outer)
        buttons.pack(fill="x", pady=4)
        ttk.Button(buttons, text="Save settings", command=self.save).pack(side="left")
        ttk.Button(buttons, text="Start (test command)", command=lambda: self.command("start")).pack(side="left", padx=8)
        ttk.Button(buttons, text="Stop", command=lambda: self.command("stop")).pack(side="left")

        self.log = ttk.LabelFrame(outer, text="Activity", padding=8)
        self.log.pack(fill="both", expand=True, pady=(12, 0))
        self.log_text = ttk.Label(self.log, text="Companion panel started. Waiting for the Geode mod to connect.", wraplength=480)
        self.log_text.pack(anchor="w")

        ttk.Label(outer, text="Prototype only: these controls do not start a real broadcast yet.", foreground="#9a6500").pack(anchor="w", pady=(10, 0))
        self.root.after(1000, self.refresh)

    def _field(self, parent, label, variable, row):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", padx=(0, 12), pady=3)
        ttk.Entry(parent, textvariable=variable, width=42).grid(row=row, column=1, sticky="ew", pady=3)
        parent.columnconfigure(1, weight=1)

    def save(self):
        try:
            cfg = {
                "server_url": self.url.get().strip(),
                "width": int(self.width.get()),
                "height": int(self.height.get()),
                "fps": int(self.fps.get()),
                "bitrate": int(self.bitrate.get()),
            }
            if not cfg["server_url"].startswith(("rtmp://", "rtmps://")):
                raise ValueError("URL must start with rtmp:// or rtmps://")
            if not 320 <= cfg["width"] <= 3840 or not 240 <= cfg["height"] <= 2160:
                raise ValueError("Resolution is outside supported UI limits")
            if not 15 <= cfg["fps"] <= 120 or not 500000 <= cfg["bitrate"] <= 20000000:
                raise ValueError("FPS or bitrate is outside supported UI limits")
            with STATE.lock:
                STATE.config = cfg
                STATE.command = "update"
                STATE.message = "Settings saved in companion panel"
                STATE.updated = time.time()
            self.log_text.configure(text="Settings saved locally. The mod integration is not connected yet.")
        except ValueError as exc:
            self.log_text.configure(text=f"Settings error: {exc}")

    def command(self, name):
        with STATE.lock:
            STATE.command = name
            STATE.message = f"{name.title()} command queued"
            STATE.updated = time.time()
        self.log_text.configure(text=f"{name.title()} command queued locally; no encoder backend is connected.")

    def refresh(self):
        state = STATE.snapshot()
        self.status.set("Mod connected" if state["connected"] else "Bridge waiting — mod not connected")
        self.root.after(1000, self.refresh)


if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    root = Tk()
    Panel(root)
    root.mainloop()
