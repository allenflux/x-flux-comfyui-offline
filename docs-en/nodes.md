# X-Flux · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### XLabsNodes

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Apply Advanced Flux ControlNet](ports-01.md#node-1) | `ApplyAdvancedFluxControlNet` | 5 / 1 | `ControlNetCondition` |
| [Apply Advanced Flux IPAdapter](ports-01.md#node-2) | `ApplyAdvancedFluxIPAdapter` | 6 / 0 | `MODEL` |
| [Apply Flux ControlNet](ports-01.md#node-3) | `ApplyFluxControlNet` | 3 / 1 | `ControlNetCondition` |
| [Apply Flux IPAdapter](ports-01.md#node-4) | `ApplyFluxIPAdapter` | 4 / 0 | `MODEL` |
| [Load Flux ControlNet](ports-01.md#node-5) | `LoadFluxControlNet` | 2 / 0 | `FluxControlNet` |
| [Load Flux IPAdatpter](ports-01.md#node-6) | `LoadFluxIPAdapter` | 3 / 0 | `IP_ADAPTER_FLUX` |
| [Load Flux LoRA](ports-01.md#node-7) | `FluxLoraLoader` | 3 / 0 | `MODEL` |
| [Xlabs Sampler](ports-01.md#node-8) | `XlabsSampler` | 9 / 2 | `LATENT` |
