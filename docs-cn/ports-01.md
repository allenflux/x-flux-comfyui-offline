# x-flux-comfyui · 接线图册

[返回节点索引](../Readme.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ApplyAdvancedFluxControlNet`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Apply Advanced Flux ControlNet"]
    A["controlnet · FluxControlNet<br/>image · IMAGE<br/>strength · FLOAT<br/>start · FLOAT<br/>另有 1 项"] -->|必填| N
    B["controlnet_condition · ControlNetCondition"] -->|可选| N
    N -->|输出| Z["controlnet_condition · ControlNetCondition"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `controlnet` | `FluxControlNet` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `controlnet_condition` | `ControlNetCondition` | — |
| 输出 1 | `controlnet_condition` | `ControlNetCondition` | — |

<a name="node-2"></a>

### Apply Advanced Flux IPAdapter

工作流标识 `ApplyAdvancedFluxIPAdapter`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Apply Advanced Flux IPAdapter"]
    A["model · MODEL<br/>ip_adapter_flux · IP_ADAPTER_FLUX<br/>image · IMAGE<br/>begin_strength · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `ip_adapter_flux` | `IP_ADAPTER_FLUX` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `begin_strength` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `end_strength` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `smothing_type` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-3"></a>

### Apply Flux ControlNet

工作流标识 `ApplyFluxControlNet`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Apply Flux ControlNet"]
    A["controlnet · FluxControlNet<br/>image · IMAGE<br/>strength · FLOAT"] -->|必填| N
    B["controlnet_condition · ControlNetCondition"] -->|可选| N
    N -->|输出| Z["controlnet_condition · ControlNetCondition"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `controlnet` | `FluxControlNet` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `controlnet_condition` | `ControlNetCondition` | — |
| 输出 1 | `controlnet_condition` | `ControlNetCondition` | — |

<a name="node-4"></a>

### Apply Flux IPAdapter

工作流标识 `ApplyFluxIPAdapter`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Apply Flux IPAdapter"]
    A["model · MODEL<br/>ip_adapter_flux · IP_ADAPTER_FLUX<br/>image · IMAGE<br/>ip_scale · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `ip_adapter_flux` | `IP_ADAPTER_FLUX` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `ip_scale` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-5"></a>

### Load Flux ControlNet

工作流标识 `LoadFluxControlNet`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Load Flux ControlNet"]
    A["model_name · COMBO<br/>controlnet_path · COMBO"] -->|必填| N
    N -->|输出| Z["ControlNet · FluxControlNet"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `controlnet_path` | `COMBO` | 下拉选项 |
| 输出 1 | `ControlNet` | `FluxControlNet` | — |

<a name="node-6"></a>

### Load Flux IPAdatpter

工作流标识 `LoadFluxIPAdapter`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Load Flux IPAdatpter"]
    A["ipadatper · COMBO<br/>clip_vision · COMBO<br/>provider · COMBO"] -->|必填| N
    N -->|输出| Z["ipadapterFlux · IP_ADAPTER_FLUX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ipadatper` | `COMBO` | 下拉选项 |
| 必填 | `clip_vision` | `COMBO` | 下拉选项 |
| 必填 | `provider` | `COMBO` | 下拉选项 |
| 输出 1 | `ipadapterFlux` | `IP_ADAPTER_FLUX` | — |

<a name="node-7"></a>

### Load Flux LoRA

工作流标识 `FluxLoraLoader`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Load Flux LoRA"]
    A["model · MODEL<br/>lora_name · COMBO<br/>strength_model · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `strength_model` | `FLOAT` | -100.0 ～ 100.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-8"></a>

### Xlabs Sampler

工作流标识 `XlabsSampler`　·　菜单 `XLabsNodes`

```mermaid
flowchart LR
    N["Xlabs Sampler"]
    A["model · MODEL<br/>conditioning · CONDITIONING<br/>neg_conditioning · CONDITIONING<br/>noise_seed · INT<br/>另有 5 项"] -->|必填| N
    B["latent_image · LATENT<br/>controlnet_condition · ControlNetCondition"] -->|可选| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `neg_conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 100 |
| 必填 | `timestep_to_start_cfg` | `INT` | 0 ～ 100 |
| 必填 | `true_gs` | `FLOAT` | 0 ～ 100 |
| 必填 | `image_to_image_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `controlnet_condition` | `ControlNetCondition` | — |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

[返回节点索引](../Readme.md#catalog)
