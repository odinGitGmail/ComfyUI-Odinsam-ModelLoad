<div align="center">
  <h1>OdinSam ModelLoad（模型加载）</h1>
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
    ComfyUI <b>模型加载节点</b>：一个节点同时加载扩散模型、CLIP 和 VAE。
    控件和加载过程调用官方 <code>UNETLoader</code>、<code>CLIPLoader</code>、<code>VAELoader</code>。
  </p>
  <p>
    <b>节点：</b> <code>ModelLoad</code> /
    模型加载 (OdinSam)<br>
    <b>分类：</b> <code>OdinSam/ModelLoad</code> ·
    <b>Registry：</b> <code>odinsam-modelload</code>
  </p>
  <p>
    <img src="docs/images/node.png" alt="模型加载节点外观" width="420">
  </p>
</div>

## 功能

| 能力 | 说明 |
|------|------|
| 一个节点 | 代替单独的 UNET 加载器、CLIP 加载器、VAE 加载器 |
| 官方列表 | 文件名、权重精度、CLIP 类型、VAE 名称都取自这三个官方节点 |
| 三项都加载 | 每次执行都会加载扩散模型、CLIP 和 VAE |
| 控件 | UNet名称、数据类型、CLIP名称、类型、设备、vae名称 |
| 高级项 | 数据类型和设备保持官方高级控件，由 **隐藏高级选项** 控制 |
| 输出口 | `MODEL` / `CLIP` / `VAE`，显示名为模型、CLIP、VAE |
| OdinSamKit | 可选：控件中文标签 |

### 控件

| 控件 | 官方来源 | 说明 |
|------|----------|------|
| UNet名称 | `UNETLoader` | `diffusion_models` 目录中的文件 |
| 数据类型 | `UNETLoader` | 高级项。精度列表与官方加载器相同 |
| CLIP名称 | `CLIPLoader` | `text_encoders` 目录中的文件 |
| 类型 | `CLIPLoader` | 类型列表与官方相同，包含 `flux2` |
| 设备 | `CLIPLoader` | 高级项。`default` 或 `cpu`。选 `cpu` 时 CLIP 在 CPU 上加载 |
| vae名称 | `VAELoader` | 含官方内置项，例如 taesd 和 `pixel_space` |

没有输入口。

| 口 | 类型 | 接到 |
|----|------|------|
| 模型 | `MODEL` | KSampler 的 model |
| CLIP | `CLIP` | CLIP 文本编码 |
| VAE | `VAE` | VAE 解码，或其他需要 VAE 的节点 |

## 与 OdinSamKit

**业务逻辑不依赖 KIT。** 未安装时节点仍可运行。控件名保持 `unet_name`、`weight_dtype`、`clip_name`、`type`、`device`、`vae_name`。输出口名称仍是模型、CLIP、VAE。

| 项 | 要求 |
|----|------|
| **最低 KIT 版本** | **OdinSamKit ≥ 0.2.0** |
| 探测 | 浏览器控制台：`window.OdinSamKit.version` |
| 关系 | **弱依赖 / 可选增强** |

不要求跟到每一个 KIT 小版本。嵌入配置只有 `labels`。

## 安装

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/odinGitGmail/ComfyUI-Odinsam-ModelLoad.git ModelLoad
# 可选 UI 增强
git clone <OdinSamKit 地址> OdinSamKit
```

或把 `ModelLoad`（以及可选的 `OdinSamKit`）放到 `custom_nodes` 后重启 ComfyUI。

也可通过 Registry / Manager 安装： **`odinsam-modelload`**。

节点菜单：**模型加载 (OdinSam)**（分类 `OdinSam/ModelLoad`）。

## 最小连线

```text
模型加载 (OdinSam)
  模型 → KSampler model
  CLIP → CLIP 文本编码
  VAE  → VAE 解码
```

文件选法和三个官方加载器相同。Flux 2 那组就是扩散模型、类型为 `flux2` 的 CLIP，以及对应的 VAE。

## 许可证

MIT
