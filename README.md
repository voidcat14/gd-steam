#NOTE
this mod was made by ai
i cant do c++



# GD Stream

A Geometry Dash streaming project with a separate desktop companion control panel.

## Projects

- **GD Stream** is the Geode mod responsible for capturing Geometry Dash and connecting the capture pipeline to an encoder.
- **[Encoder API](https://github.com/voidcat14/encoder-api)** is a separate reusable media API. This repository declares it as a dependency; this project does not modify it.
- **Companion Control Panel** is a standalone desktop window for stream configuration and remote controls.

## Companion control panel

The first companion-panel prototype is in `companion/control_panel.py`.

Requirements: Python 3.10+ with Tkinter available.

Run it on Windows:
```powershell
py -3 companion/control_panel.py
```

It opens a separate window and binds its JSON API to loopback only at `127.0.0.1:47821`.

Endpoints:
- `GET /api/v1/status` — read current panel state and configuration.
- `POST /api/v1/command` — submit `start`, `stop`, or `update` commands.

Example update body:
```json
{
  "command": "update",
  "config": {
    "server_url": "rtmps://example.invalid/live",
    "width": 1280,
    "height": 720,
    "fps": 60,
    "bitrate": 4500000
  }
}
```

**Prototype limitation:** the companion app currently stores settings and commands locally. The Geode mod has not yet been connected to this local API, and the UI does not itself capture, encode, or transmit media. Start/Stop are currently test commands, not a live broadcast.

Do not put a real stream key in the server URL. A secure credential flow still needs to be implemented.

## Current implementation status

- [x] Geode project scaffold and metadata
- [x] In-game menu entry
- [x] Encoder API dependency declaration
- [x] Node IDs dependency and stable menu-node lookup
- [x] Output configuration settings in Geode
- [x] Separate desktop companion-window prototype
- [x] Loopback-only JSON status/configuration/command API
- [ ] Connect Geode mod to companion API
- [ ] Capture Geometry Dash frames
- [ ] Capture/mix game audio
- [ ] Secure stream-key entry and storage
- [ ] Connect captured media to Encoder API
- [ ] Implement and validate codec/output backend
- [ ] Actual RTMP/RTMPS transmission
- [ ] Live connection status, bitrate, dropped-frame and error reporting

## Windows Smart App Control

This project does not attempt to bypass Windows security or change Smart App Control settings. Release builds should use the normal Geode package format, publish SHA-256 checksums, and be signed with a trusted code-signing certificate if one becomes available. Unsigned builds may still be blocked by Smart App Control; no source-code change can guarantee otherwise.

## Build

Install the Geode SDK and CLI, then run:
```sh
geode build
```

The GitHub Actions workflow builds the configured platform targets. A successful compile is not proof that capture, encoding, or live streaming works on every platform.
