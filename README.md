# ULTRON

**Offline-first assistant foundation for Windows and Android.**

This repository contains the source code directly. It does not depend on a prebuilt source archive.

## Current working foundation

### Windows desktop
- Native Tkinter desktop interface.
- Local notes saved on the device.
- Read-only search across TXT, Markdown, HTML, CSV, JSON, XML and LOG files.
- Command-line mode with `python -m ultron_core.main --cli`.
- No account, API key, telemetry, or cloud service required.

### Android
- Native Android companion shell.
- Offline status screen.
- No network, microphone, accessibility, SMS, contacts, or other sensitive permissions requested by this starter.

## Offline boundary

ULTRON can search local files and previously saved content while offline. It cannot retrieve new live websites or current internet results without a connection. Optional online AI and live search are future integrations.

## Build on Windows

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m pytest -q
python -m ultron_core.main
```

## Build Android

Install JDK 17 and Android SDK Platform 35, then:

```powershell
cd android
gradle assembleDebug
```

The GitHub Actions workflow builds the Windows desktop package and Android debug APK and uploads both as artifacts.

## Safety and privacy

- The core does not execute arbitrary shell commands from user or model text.
- Local document search is read-only and bounded by file type and size.
- The Android starter requests no sensitive permissions.
- Any future device-control feature must use explicit OS permissions and user confirmation for consequential actions.

## Project status

This is a working foundation, not the finished ULTRON vision. Voice recognition, speech output, local language-model integration, authenticated Windows–Android pairing, and approved device-control tools remain planned work.

## License

MIT. Review third-party licenses before redistributing dependencies or models.
