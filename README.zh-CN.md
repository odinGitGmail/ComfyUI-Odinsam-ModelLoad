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
    <b>包名：</b> <code>odinsam-modelload</code>
  </p>
</div>

## 功能

| 能力 | 说明 |
|------|------|
| 一个节点 | 代替单独的 UNET 加载器、CLIP 加载器、VAE 加载器 |
| 官方列表 | 文件名、权重精度、CLIP 类型、VAE 名称都取自这三个官方节点 |
| 三项都加载 | 每次执行都会加载扩散模型、CLIP 和 VAE |
| 高级项 | 数据类型和 CLIP 设备保持官方高级控件 |
| 输出口 | `MODEL` / `CLIP` / `VAE`，显示名为模型、CLIP、VAE |
| OdinSamKit | 可选，只负责控件中文标签 |

## 控件

节点上的顺序：

| 控件 | 官方来源 | 说明 |
|------|----------|------|
| UNet名称 | `UNETLoader` | `diffusion_models` 目录中的文件 |
| 数据类型 | `UNETLoader` | 高级项。精度列表与官方加载器相同 |
| CLIP名称 | `CLIPLoader` | `text_encoders` 目录中的文件 |
| 类型 | `CLIPLoader` | 类型列表与官方相同，包含 `flux2` |
| 设备 | `CLIPLoader` | 高级项。`default` 或 `cpu`。选 `cpu` 时 CLIP 在 CPU 上加载 |
| vae名称 | `VAELoader` | 含官方内置项，例如 taesd 和 `pixel_space` |

没有输入口。数据类型和设备由 ComfyUI 自己的 **隐藏高级选项** 控制。

## 输出口

| 口 | 类型 | 接到 |
|----|------|------|
| 模型 | `MODEL` | KSampler 的 model |
| CLIP | `CLIP` | CLIP 文本编码 |
| VAE | `VAE` | VAE 解码，或其他需要 VAE 的节点 |

## 与 OdinSamKit

**加载不依赖 KIT。** 未安装时节点仍能跑。控件名保持 `unet_name`、`weight_dtype`、`clip_name`、`type`、`device`、`vae_name`。输出口名称仍是模型、CLIP、VAE。

| 项 | 要求 |
|----|------|
| 作用 | 仅中文标签 |
| 探测 | 浏览器控制台：`window.OdinSamKit.version` |
| 关系 | **弱依赖 / 可选增强** |

嵌入配置只有 `labels`。安装本包不要求修改其他 OdinSam 业务节点。

## 安装

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/odinGitGmail/ComfyUI-Odinsam-ModelLoad.git ComfyUI-OdinSam-ModelLoad
# 可选界面套件
git clone <OdinSamKit 地址> OdinSamKit
```

重启 ComfyUI。节点菜单：**模型加载 (OdinSam)**（分类 `OdinSam/ModelLoad`）。

也可通过 Registry / Manager 安装：**`odinsam-modelload`**。

## 最小接线

```text
模型加载 (OdinSam)
  模型 → KSampler model
  CLIP → CLIP 文本编码
  VAE  → VAE 解码
```

文件选法和三个官方加载器相同。原先 Flux 2 那组图里，就是扩散模型、类型为 `flux2` 的 CLIP，以及对应的 VAE。

## 许可证

MIT
