# X-Flux

简体中文 · [English](README.en.md)

## 简介

为 FLUX 采样组合 LoRA、ControlNet 和 IP-Adapter。

**主要功能**

- 叠加多个控制条件并设置各自的起止进度
- 分别设置 IP-Adapter 的起始强度和结束强度
- 支持为 FLUX 模型加载 LoRA

<a name="catalog"></a>

[查看全部 8 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>分别控制画面构图与风格</summary>

相关节点　[Apply Flux ControlNet](docs-cn/ports-01.md#node-3) · [Apply Flux IPAdapter](docs-cn/ports-01.md#node-4) · [Xlabs Sampler](docs-cn/ports-01.md#node-8)

![分别控制画面构图与风格](docs-cn/art/workflow.svg)

![Apply Flux ControlNet 接线图](docs-cn/art/node-003.svg)

</details>

<details>
<summary>用深度图引导 FLUX 构图</summary>

![用深度图引导 FLUX 构图](assets/image1.png)

</details>

<details>
<summary>调整采样步数与引导强度</summary>

![调整采样步数与引导强度](guide/sampler.png)

</details>

## ComfyUI 工作流

在画布上添加 [Apply Flux ControlNet](docs-cn/ports-01.md#node-3)。

让控制图决定主体位置和画面结构，用参考图引导外观。固定采样种子后，分别调整两路引导强度，观察布局和风格的变化。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install x-flux-comfyui-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Xlabs Sampler`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
