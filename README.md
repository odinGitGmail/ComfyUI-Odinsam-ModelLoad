<div align="center">
  <h1>OdinSam ModelLoad</h1>
  <p>
    <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-yellow.svg"></a>
    <a href="pyproject.toml"><img alt="Version" src="https://img.shields.io/badge/version-0.1.0-blue.svg"></a>
    <a href="https://github.com/comfyanonymous/ComfyUI"><img alt="ComfyUI" src="https://img.shields.io/badge/ComfyUI-Custom%20Node-00b894.svg"></a>
    <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-%3E%3D3.9-3776AB.svg"></a>
    <a href="https://registry.comfy.org"><img alt="Registry" src="https://img.shields.io/badge/Registry-odinsam--modelload-6c5ce7.svg"></a>
  </p>
  <p>
    <a href="README.md">English</a> ·
    <a href="README.zh-CN.md">中文</a>
  </p>
  <p>
    ComfyUI <b>model loader</b>: one node for the diffusion model, CLIP, and VAE.
    Widgets and loading call the official <code>UNETLoader</code>, <code>CLIPLoader</code>, and <code>VAELoader</code>.
  </p>
  <p>
    <b>Node:</b> <code>ModelLoad</code> /
    模型加载 (OdinSam)<br>
    <b>Category:</b> <code>OdinSam/ModelLoad</code> ·
    <b>Package:</b> <code>odinsam-modelload</code>
  </p>
</div>

## Features

| Feature | Notes |
|---------|--------|
| One node | Replaces a separate UNET loader, CLIP loader, and VAE loader |
| Official lists | File names, weight dtypes, CLIP types, and VAE names come from those loaders |
| Always loads three | Each run loads the diffusion model, CLIP, and VAE |
| Advanced widgets | Weight dtype and CLIP device stay official advanced widgets |
| Outputs | `MODEL` / `CLIP` / `VAE`, named 模型, CLIP, VAE |
| OdinSamKit | Optional Chinese widget labels |

## Widgets

Order on the node:

| Widget | Official source | Notes |
|--------|-----------------|-------|
| UNet名称 | `UNETLoader` | Files in `diffusion_models` |
| 数据类型 | `UNETLoader` | Advanced. Same dtype list as the official loader |
| CLIP名称 | `CLIPLoader` | Files in `text_encoders` |
| 类型 | `CLIPLoader` | Same type list, including `flux2` |
| 设备 | `CLIPLoader` | Advanced. `default` or `cpu`. `cpu` loads CLIP on CPU |
| vae名称 | `VAELoader` | Includes official built-ins such as taesd and `pixel_space` |

There are no input sockets. 数据类型 and 设备 use ComfyUI’s own **隐藏高级选项** toggle.

## Outputs

| Socket | Type | Connect to |
|--------|------|------------|
| 模型 | `MODEL` | KSampler `model` |
| CLIP | `CLIP` | CLIP Text Encode |
| VAE | `VAE` | VAE Decode, or any node that takes a VAE |

## OdinSamKit

**Loading does not require KIT.** Without it the node still runs. Widget names stay `unet_name`, `weight_dtype`, `clip_name`, `type`, `device`, `vae_name`. Output names stay 模型, CLIP, VAE.

| Item | Requirement |
|------|-------------|
| Role | Chinese labels only |
| Check | Browser console: `window.OdinSamKit.version` |
| Relationship | **Weak / optional enhancement** |

Embedded config is `labels` only. Other OdinSam nodes do not need changes for this package.

## Install

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/odinGitGmail/ComfyUI-Odinsam-ModelLoad.git ComfyUI-OdinSam-ModelLoad
# optional UI kit
git clone <OdinSamKit-repo> OdinSamKit
```

Restart ComfyUI. Node: **模型加载 (OdinSam)** under `OdinSam/ModelLoad`.

Or install via Comfy Registry / Manager: **`odinsam-modelload`**.

## Minimal wiring

```text
模型加载 (OdinSam)
  模型 → KSampler model
  CLIP → CLIP Text Encode
  VAE  → VAE Decode
```

Pick the same files you would pick on the three official loaders. For the Flux 2 setup in the original graph, that is the diffusion model, a CLIP whose type is `flux2`, and the matching VAE.

## License

MIT
