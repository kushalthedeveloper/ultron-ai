# ULTRON

**Offline-first, voice-first AI agent for Windows and Android.**

ULTRON is intended for public use: local-first, private by default, and usable without an account, API key, subscription, telemetry, or cloud dependency for its offline core.

## Offline capabilities

- Index and search local documents (TXT, Markdown, HTML, CSV, JSON, XML and logs).
- Search saved webpages and offline HTML archives.
- Open indexed local files and supported installed applications.
- Save and recall private local notes.
- Use locally installed speech-recognition, text-to-speech, and language models.
- Run Windows desktop workflows locally and use the Android companion for supported phone actions.

**Offline web clarification:** while disconnected, ULTRON can search and open websites/pages saved and indexed before going offline. New live websites and current internet search results require connectivity; this is handled by a separate optional online layer.

## Get the source

The complete source tree is in [ultron-ai-source.tar.xz](./ultron-ai-source.tar.xz). It includes Windows, Android, shared protocol, tests, documentation, and the CI build workflow.

Extract with 7-Zip, or use Windows tar:

```powershell
mkdir ultron-source
tar -xJf .\ultron-ai-source.tar.xz -C .\ultron-source
cd .\ultron-source
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -e ".[dev]"
py -m pytest -q
py -m ultron_core.main
```

See the extracted README for offline voice and local model setup. Android project files are in `android/`.

## Build

The repository's GitHub Actions workflow runs Python tests, packages the Windows desktop build, and compiles an Android debug APK. Download generated artifacts from the Actions run after it completes.

## Privacy and safety

- No telemetry, account system, or hosted backend is included in the offline core.
- The optional local model endpoint is restricted to loopback.
- No arbitrary shell-execution tool is exposed to model output.
- Sensitive actions require explicit user review and confirmation.
- ULTRON does not bypass operating-system locks or authentication.

## License

MIT. Third-party models and optional dependencies retain their own licenses; review those terms before redistribution.
