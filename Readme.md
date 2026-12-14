<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="X-Flux · 结合结构控制图与参考图引导采样"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a></p>

为 FLUX 采样组合 LoRA、ControlNet 和 IP-Adapter。可用控制图限定画面结构，以参考图引导外观，再通过 XlabsSampler 生成结果。

## 使用示例

![加载生成模型 → 接入结构控制图 → 调整参考图影响强度 → 采样检查构图与风格](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.6**　·　**8** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install x-flux-comfyui-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Apply Advanced Flux ControlNet**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Apply Advanced Flux ControlNet](docs-cn/ports-01.md#node-1) | `ApplyAdvancedFluxControlNet` | 5 / 1 | `ControlNetCondition` |
| [Apply Advanced Flux IPAdapter](docs-cn/ports-01.md#node-2) | `ApplyAdvancedFluxIPAdapter` | 6 / 0 | `MODEL` |
| [Apply Flux ControlNet](docs-cn/ports-01.md#node-3) | `ApplyFluxControlNet` | 3 / 1 | `ControlNetCondition` |
| [Apply Flux IPAdapter](docs-cn/ports-01.md#node-4) | `ApplyFluxIPAdapter` | 4 / 0 | `MODEL` |
| [Load Flux ControlNet](docs-cn/ports-01.md#node-5) | `LoadFluxControlNet` | 2 / 0 | `FluxControlNet` |
| [Load Flux IPAdatpter](docs-cn/ports-01.md#node-6) | `LoadFluxIPAdapter` | 3 / 0 | `IP_ADAPTER_FLUX` |
| [Load Flux LoRA](docs-cn/ports-01.md#node-7) | `FluxLoraLoader` | 3 / 0 | `MODEL` |
| [Xlabs Sampler](docs-cn/ports-01.md#node-8) | `XlabsSampler` | 9 / 2 | `LATENT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# x-flux-comfyui-offline

Offline-ready, memory-guarded repackaging of [x-flux-comfyui](https://github.com/XLabs-AI/x-flux-comfyui) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`1` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `2` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `11` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
