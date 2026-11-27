# ULTRON

**Offline-first, voice-first AI agent for Windows and Android.**

ULTRON is designed as a public, privacy-first assistant. Its core workflows run locally and do not require an account, API key, subscription, telemetry, or cloud service.

## Offline-first design

When disconnected, ULTRON can:
- Search documents and folders indexed on the device.
- Search and open previously saved HTML pages and offline web archives.
- Open local files and installed applications through platform APIs.
- Store and recall private notes locally.
- Use locally installed speech and language models.

A disconnected device cannot fetch brand-new live websites or current internet search results. Online browsing and hosted AI are separate optional capabilities and are not required by the offline core.

## Source package

The initial source snapshot is provided in [ultron-ai-source.zip](./ultron-ai-source.zip). It contains the Windows agent, Android companion, shared command schema, tests, docs, and build workflow.

To extract on Windows:

```powershell
Expand-Archive .\ultron-ai-source.zip -DestinationPath .
cd .\ultron-ai
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -e ".[dev]"
py -m pytest -q
py -m ultron_core.main
```

See the archive's README for offline voice and local-model setup.

## Safety and privacy

- No arbitrary shell-execution tool is exposed to the assistant.
- The default model endpoint is loopback-only.
- Sensitive actions require explicit review and confirmation.
- ULTRON does not bypass operating-system locks or authentication.
- No telemetry or remote backend is included.

## License

MIT. See the LICENSE file inside the source archive. Third-party models and optional dependencies retain their own licenses.
