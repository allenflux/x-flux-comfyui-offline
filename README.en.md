# X-Flux

[简体中文](Readme.md) · English

## About

Combine LoRAs, ControlNet, and IP-Adapter in FLUX sampling. Use a control image to guide composition and a reference image to shape appearance.

**Features**

- Stackable controls with individual start and end points
- Independent starting and ending strengths for IP-Adapter
- LoRA loading for FLUX models

<a name="catalog"></a>

[Browse all 8 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Guide composition and style independently</summary>

Nodes · [Apply Flux ControlNet](docs-en/ports-01.md#node-3) · [Apply Flux IPAdapter](docs-en/ports-01.md#node-4) · [Xlabs Sampler](docs-en/ports-01.md#node-8)

![Guide composition and style independently (Chinese diagram)](docs-cn/art/workflow.svg)

![Apply Flux ControlNet wiring diagram](docs-cn/art/node-003.svg)

</details>

<details>
<summary>Guide FLUX composition with a depth map</summary>

![Guide FLUX composition with a depth map](assets/image1.png)

</details>

<details>
<summary>Adjust sampling steps and guidance strength</summary>

![Adjust sampling steps and guidance strength](guide/sampler.png)

</details>

## ComfyUI workflow

Start with [Apply Flux ControlNet](docs-en/ports-01.md#node-3).

1. Load the generation model.
2. Connect the structural control image.
3. Tune the reference image strength.
4. Sample and check composition and style.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install x-flux-comfyui-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Xlabs Sampler`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](Readme.md#original)
