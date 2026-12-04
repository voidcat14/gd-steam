# GD Stream

## Development disclosure

Some or much of this project's code, including its C++ code, was created with AI assistance. I am still learning programming and do not know every language or tool used here yet. Using AI is part of how I am learning and building this project.

Please be respectful. Do not mock, harass, or send hate because I use AI or because I am still learning. Helpful feedback, bug reports, code reviews, and respectful contributions are welcome. I appreciate people helping me improve.

AI-assisted code is reviewed and tested as part of development. I check changes and run available builds or tests where possible. Testing is ongoing and may not cover every feature, device, or platform, so please check the project’s build status and report anything that needs attention. I am learning from the process and improving the project as I go.

A Geometry Dash capture and streaming mod project by Voidcat.

## Editions

This repository is being organized to support two editions:

- **Encoder API edition** — uses the separate [Encoder API](https://github.com/voidcat14/encoder-api), which is reusable by other compatible mods and applications.
- **Standalone edition (planned)** — will include its own encoder inside GD Stream and will not require Encoder API to be installed.

The standalone edition is a planned development target, not a completed feature in this branch yet. The current source still includes the Encoder API dependency. Do not remove that dependency from this edition until a built-in encoder has been implemented and verified.

## Dependencies in the current edition

- `voidcat.encoder-api` — currently required by the existing implementation.
- `geode.node-ids` — used for stable node IDs in the Geometry Dash menu.

Node IDs is a GD Stream dependency, not an Encoder API dependency. Other Encoder API clients that do not modify Geometry Dash menus do not need it.

## Current implementation status

- [x] Geode project scaffold and metadata
- [x] In-game menu entry
- [x] Encoder API dependency declaration
- [x] Node IDs dependency and stable menu-node lookup
- [x] Runtime Encoder API version check
- [x] Basic output configuration settings
- [x] Multi-platform build workflow
- [ ] Built-in encoder implementation for the standalone edition
- [ ] Capture Geometry Dash frames
- [ ] Capture and mix game audio
- [ ] Secure stream-key entry and storage
- [ ] Connect captured media to an encoder
- [ ] Start/stop controls and live status
- [ ] Actual encoding and RTMP/RTMPS transmission

> [!WARNING]
> **This project does not broadcast yet.** The current Encoder API integration checks the API interface, but the capture pipeline, codec/output backends, and live transmission are unfinished. The planned standalone edition is not available until its own encoder is implemented and tested.

## Configure

Open GD Stream's Geode settings to configure the intended RTMP/RTMPS ingest URL, output resolution, frame rate, and bitrate. Do not put a real stream key in settings; secure key entry is not implemented.

## Platforms

The workflow is configured for Windows, macOS, iOS, Android 32-bit, and Android 64-bit. Build targets do not guarantee that capture, encoding, and live output are supported on every platform.

## Build

Install the Geode SDK and CLI, then run:

```sh
geode build
```

## Source

[GitHub repository](https://github.com/voidcat14/gd-steam)

## Releases

Push a version tag to trigger the release workflow:

```sh
git tag v0.1.0
git push origin v0.1.0
```
