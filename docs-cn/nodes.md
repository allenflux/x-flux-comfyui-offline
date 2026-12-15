# X-Flux · 节点索引

[返回项目首页](../Readme.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<a name="group-1"></a>

### XLabsNodes

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Apply Advanced Flux ControlNet](ports-01.md#node-1) | `ApplyAdvancedFluxControlNet` | 5 / 1 | `ControlNetCondition` |
| [Apply Advanced Flux IPAdapter](ports-01.md#node-2) | `ApplyAdvancedFluxIPAdapter` | 6 / 0 | `MODEL` |
| [Apply Flux ControlNet](ports-01.md#node-3) | `ApplyFluxControlNet` | 3 / 1 | `ControlNetCondition` |
| [Apply Flux IPAdapter](ports-01.md#node-4) | `ApplyFluxIPAdapter` | 4 / 0 | `MODEL` |
| [Load Flux ControlNet](ports-01.md#node-5) | `LoadFluxControlNet` | 2 / 0 | `FluxControlNet` |
| [Load Flux IPAdatpter](ports-01.md#node-6) | `LoadFluxIPAdapter` | 3 / 0 | `IP_ADAPTER_FLUX` |
| [Load Flux LoRA](ports-01.md#node-7) | `FluxLoraLoader` | 3 / 0 | `MODEL` |
| [Xlabs Sampler](ports-01.md#node-8) | `XlabsSampler` | 9 / 2 | `LATENT` |
