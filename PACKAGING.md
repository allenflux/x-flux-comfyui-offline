# Packaging & Hardening Summary — `x-flux-comfyui-offline`

| Field | Value |
| --- | --- |
| Package Name | `x-flux-comfyui-offline` |
| Version | `1.0.1` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/XLabs-AI/x-flux-comfyui` (`unknown`) |
| Python Files Modified | `6` / `19` |
| OOM Preflight Call Sites Guarded | `1` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `11` |
| Runtime `pip` Calls Neutralized | `2` |
| `torch.cuda.empty_cache()` Guarded | `1` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |
