# GD Stream

A Geode mod project aiming to stream Geometry Dash directly to live platforms without OBS.

## Current status

This repository is the initial Geode project scaffold.

- [x] Geode mod project and metadata
- [x] In-game GD Stream menu button
- [x] GitHub Actions build workflow
- [ ] Capture Geometry Dash frames
- [ ] Capture game audio
- [ ] Hardware/software video encoding
- [ ] RTMP/RTMPS output and platform presets
- [ ] Stream configuration UI and secure stream-key storage

**Important:** The current prototype does not broadcast video or audio yet. The streaming engine requires platform-specific capture, audio, encoder, and network work.

## Build

Install the Geode SDK and CLI, then run:

```sh
geode build
```

The GitHub Actions workflow builds the Windows version on pushes and creates a release when a version tag (for example, `v0.1.0`) is pushed.
