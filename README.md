# GD Stream

A Geode mod project aiming to stream Geometry Dash directly to live platforms without OBS.

## Platform build targets

GitHub Actions is configured to build the Geode mod for:

- Windows (Win64)
- macOS
- iOS
- Android 32-bit
- Android 64-bit

The workflow combines platform builds into a single distributable .geode package and attaches it to GitHub Releases when a version tag such as v0.1.0 is pushed.

## Current implementation status

- [x] Geode project scaffold and metadata
- [x] In-game GD Stream menu entry
- [x] Automated multi-platform build workflow
- [x] Combined build artifact and tagged GitHub Releases
- [ ] In-game stream configuration interface
- [ ] Platform-specific game-frame capture
- [ ] Game audio capture and mixing
- [ ] Video encoding (hardware acceleration where available)
- [ ] RTMP/RTMPS transport and service presets (Twitch, YouTube Live, and compatible services)
- [ ] Secure handling of stream credentials

**Important:** Building the mod for a platform does not mean live streaming is implemented on that platform. The current prototype does not broadcast video or audio. Capture, audio, encoding, and network transport must be implemented and tested separately on each operating system. iOS in particular has stricter capture and background-execution limitations.

## Local build

Install the Geode SDK and CLI, then run:

```sh
geode build
```

## Releases

Push a version tag to build and publish a release:

```sh
git tag v0.1.0
git push origin v0.1.0
```
