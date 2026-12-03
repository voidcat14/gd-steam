# GD Stream

A Geometry Dash capture/streaming mod built on top of the reusable **Encoder API**.

## Two separate projects

- **GD Stream** captures Geometry Dash gameplay and provides the in-game streaming controls.
- **[Encoder API](https://github.com/voidcat14/encoder-api)** is a reusable audio/video encoding API. It can be used by GD Stream or any other compatible mod/application for recording, converting, or streaming media.

Encoder API is not limited to Geometry Dash or live streaming. It accepts generic video frames and audio samples and is designed for file, memory, RTMP, and RTMPS outputs.

## Dependencies

- `voidcat.encoder-api` — required generic audio/video encoding API.
- `geode.node-ids` — required stable node IDs for the Geometry Dash menu lookup used by this mod.

Node IDs is intentionally a GD Stream dependency, not an Encoder API dependency. Other Encoder API clients that do not modify Geometry Dash menus do not need it.

## Current GD Stream status

- [x] Geode project scaffold and metadata
- [x] In-game menu entry
- [x] Required Encoder API dependency
- [x] Node IDs dependency and stable menu-node lookup
- [x] Public API header synced with Encoder API v2
- [x] Detect Encoder API at runtime and display its interface version
- [x] Basic output configuration settings
- [x] Multi-platform build workflow
- [ ] Capture Geometry Dash frames
- [ ] Capture/mix game audio
- [ ] Secure stream-key entry
- [ ] Connect captured media to Encoder API
- [ ] Start/stop controls and live status
- [ ] Actual encoding and RTMP/RTMPS transmission

> [!WARNING]
> **GD Stream does not broadcast yet.** Encoder API currently provides the generic interface and session/configuration layer, but actual codec and output backends are not implemented. GD Stream's capture and audio integration are also unfinished. Neither project should be described as a working live streamer yet.

## Configure

Open GD Stream's Geode settings to configure the intended RTMP/RTMPS ingest URL and output resolution, frame rate, and bitrate. Do not put a real stream key in settings; secure key entry is not implemented.

## Platforms

The workflow builds Windows, macOS, iOS, Android 32-bit, and Android 64-bit packages. Build targets are not a guarantee that capture, encoding, and live output are supported on every platform.

## Build

Install the Geode SDK and CLI, then run:

```sh
geode build
```

## Releases

Push a version tag to trigger the release workflow:

```sh
git tag v0.1.0
git push origin v0.1.0
```
