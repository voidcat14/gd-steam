# GD Stream

## Development disclosure

Some or much of this project's code, including its C++ code, was created with AI assistance. I am still learning programming and do not know every language or tool used here yet. Using AI is part of how I am learning and building this project.

Please be respectful. Do not mock, harass, or send hate because I use AI or because I am still learning. Helpful feedback, bug reports, code reviews, and respectful contributions are welcome. I appreciate people helping me improve.

AI-assisted code is reviewed and tested as part of development. I check changes and run available builds or tests where possible. Testing is ongoing and may not cover every feature, device, or platform, so please check the project’s build status and report anything that needs attention. I am learning from the process and improving the project as I go.

A Geometry Dash streaming project by Voidcat, with development work toward a standalone edition.

## Editions

The project is intended to offer two ways to encode streams:

- **Encoder API edition** — uses the separate [Encoder API](https://github.com/voidcat14/encoder-api), a reusable media API that other compatible mods and applications can use.
- **Standalone edition (planned)** — will contain its own built-in encoder and will not require Encoder API to be installed.

The standalone edition is planned but is **not implemented yet**. The current Geode source still imports and depends on Encoder API. That dependency must remain until the built-in encoder is implemented and verified.

## Companion control panel prototype

This branch also contains an early separate desktop control-panel prototype in `companion/control_panel.py`.

It currently requires Python 3.10+ with Tkinter. Run it on Windows with:

```powershell
py -3 companion/control_panel.py
```

The prototype opens a local window and exposes a JSON API on `127.0.0.1:47821`:

- `GET /api/v1/status` — read the panel state and configuration.
- `POST /api/v1/command` — submit `start`, `stop`, or `update` commands.

**Prototype limitation:** the panel currently stores settings and test commands locally. It is not connected to the Geode mod and does not capture, encode, or transmit media. It is not yet the planned native C++ companion app.

Do not put a real stream key in the server URL. Secure credential entry and storage are not implemented.

## Current implementation status

- [x] Geode project scaffold and metadata
- [x] In-game menu entry
- [x] Encoder API dependency declaration
- [x] Node IDs dependency and stable menu-node lookup
- [x] Basic output configuration settings
- [x] Separate desktop control-panel prototype
- [x] Loopback-only JSON status/configuration/command API
- [ ] Built-in encoder for the standalone edition
- [ ] Native C++ companion application (no Python runtime)
- [ ] Connect the Geode mod to the companion app
- [ ] Capture Geometry Dash frames
- [ ] Capture and mix game audio
- [ ] Secure stream-key entry and storage
- [ ] Implement and validate codec/output backends
- [ ] Actual RTMP/RTMPS transmission
- [ ] Live connection status, bitrate, dropped-frame, and error reporting

> [!WARNING]
> **This branch does not broadcast yet.** The current Encoder API connection is not a complete capture or streaming pipeline. The standalone encoder, media capture, codec/output backends, and live transmission still need implementation and testing.

## Windows Smart App Control

This project does not attempt to bypass Windows security or change Smart App Control settings. Release builds should use the normal Geode package format, publish SHA-256 checksums, and be signed with a trusted code-signing certificate if one becomes available. Unsigned builds may still be blocked by Smart App Control; no source-code change can guarantee otherwise.

## Build

Install the Geode SDK and CLI, then run:

```sh
geode build
```

The GitHub Actions workflow builds the configured platform targets. A successful compile is not proof that capture, encoding, or live streaming works on every platform.

## Source

[GitHub repository](https://github.com/voidcat14/gd-steam)
