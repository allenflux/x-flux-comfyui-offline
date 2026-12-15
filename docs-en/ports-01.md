# X-Flux · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Apply Advanced Flux ControlNet](#node-1) | `ApplyAdvancedFluxControlNet` | 5 / 1 | `ControlNetCondition` |
| [Apply Advanced Flux IPAdapter](#node-2) | `ApplyAdvancedFluxIPAdapter` | 6 / 0 | `MODEL` |
| [Apply Flux ControlNet](#node-3) | `ApplyFluxControlNet` | 3 / 1 | `ControlNetCondition` |
| [Apply Flux IPAdapter](#node-4) | `ApplyFluxIPAdapter` | 4 / 0 | `MODEL` |
| [Load Flux ControlNet](#node-5) | `LoadFluxControlNet` | 2 / 0 | `FluxControlNet` |
| [Load Flux IPAdatpter](#node-6) | `LoadFluxIPAdapter` | 3 / 0 | `IP_ADAPTER_FLUX` |
| [Load Flux LoRA](#node-7) | `FluxLoraLoader` | 3 / 0 | `MODEL` |
| [Xlabs Sampler](#node-8) | `XlabsSampler` | 9 / 2 | `LATENT` |

<a name="node-1"></a>

### Apply Advanced Flux ControlNet

Workflow ID `ApplyAdvancedFluxControlNet` · Menu `XLabsNodes`

![Apply Advanced Flux ControlNet · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `controlnet` | `FluxControlNet` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start` | `FLOAT` | 0.0 to 1.0 |
| Required | `end` | `FLOAT` | 0.0 to 1.0 |
| Optional | `controlnet_condition` | `ControlNetCondition` | — |
| Output 1 | `controlnet_condition` | `ControlNetCondition` | — |

<a name="node-2"></a>

### Apply Advanced Flux IPAdapter

Workflow ID `ApplyAdvancedFluxIPAdapter` · Menu `XLabsNodes`

![Apply Advanced Flux IPAdapter · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `ip_adapter_flux` | `IP_ADAPTER_FLUX` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `begin_strength` | `FLOAT` | -100.0 to 100.0 |
| Required | `end_strength` | `FLOAT` | -100.0 to 100.0 |
| Required | `smothing_type` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-3"></a>

### Apply Flux ControlNet

Workflow ID `ApplyFluxControlNet` · Menu `XLabsNodes`

![Apply Flux ControlNet · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `controlnet` | `FluxControlNet` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `controlnet_condition` | `ControlNetCondition` | — |
| Output 1 | `controlnet_condition` | `ControlNetCondition` | — |

<a name="node-4"></a>

### Apply Flux IPAdapter

Workflow ID `ApplyFluxIPAdapter` · Menu `XLabsNodes`

![Apply Flux IPAdapter · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `ip_adapter_flux` | `IP_ADAPTER_FLUX` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `ip_scale` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-5"></a>

### Load Flux ControlNet

Workflow ID `LoadFluxControlNet` · Menu `XLabsNodes`

![Load Flux ControlNet · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `controlnet_path` | `COMBO` | Dropdown |
| Output 1 | `ControlNet` | `FluxControlNet` | — |

<a name="node-6"></a>

### Load Flux IPAdatpter

Workflow ID `LoadFluxIPAdapter` · Menu `XLabsNodes`

![Load Flux IPAdatpter · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ipadatper` | `COMBO` | Dropdown |
| Required | `clip_vision` | `COMBO` | Dropdown |
| Required | `provider` | `COMBO` | Dropdown |
| Output 1 | `ipadapterFlux` | `IP_ADAPTER_FLUX` | — |

<a name="node-7"></a>

### Load Flux LoRA

Workflow ID `FluxLoraLoader` · Menu `XLabsNodes`

![Load Flux LoRA · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `strength_model` | `FLOAT` | -100.0 to 100.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-8"></a>

### Xlabs Sampler

Workflow ID `XlabsSampler` · Menu `XLabsNodes`

![Xlabs Sampler · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `neg_conditioning` | `CONDITIONING` | Conditioning |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 100 |
| Required | `timestep_to_start_cfg` | `INT` | 0 to 100 |
| Required | `true_gs` | `FLOAT` | 0 to 100 |
| Required | `image_to_image_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `controlnet_condition` | `ControlNetCondition` | — |
| Output 1 | `latent` | `LATENT` | Latent samples |

[Node index](nodes.md)
