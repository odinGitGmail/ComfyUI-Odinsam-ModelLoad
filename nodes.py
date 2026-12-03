"""模型加载：一次加载扩散模型、CLIP 和 VAE。"""

from __future__ import annotations

import nodes

from .kit_bridge import embed_kit_config

_KIT_CONFIG = {
    "version": 1,
    "labels": {
        "unet_name": "UNet名称",
        "weight_dtype": "数据类型",
        "clip_name": "CLIP名称",
        "type": "类型",
        "device": "设备",
        "vae_name": "vae名称",
    },
}


def _official_widget(inputs, key):
    """从官方 INPUT_TYPES 取出控件定义。官方改分组时仍能找到。"""
    for group in ("required", "optional"):
        spec = inputs.get(group, {}).get(key)
        if spec is not None:
            return spec
    raise RuntimeError(f"官方加载器缺少控件：{key}")


class ModelLoad:
    """调用官方三个加载器，输出模型、CLIP、VAE。三项每次都会加载。"""

    CATEGORY = "OdinSam/ModelLoad"
    SEARCH_ALIASES = ["odinsam", "model load", "unet", "clip", "vae"]
    RETURN_TYPES = ("MODEL", "CLIP", "VAE")
    RETURN_NAMES = ("模型", "CLIP", "VAE")
    FUNCTION = "load"
    DESCRIPTION = embed_kit_config(
        "OdinSam 模型加载：一次加载扩散模型、CLIP 和 VAE。"
        "三个输出口分别是模型、CLIP、VAE，每次都会加载。"
        "控件和加载过程使用官方 UNETLoader、CLIPLoader、VAELoader。"
        "数据类型和设备沿用官方高级项，由「隐藏高级选项」控制。"
        "可选安装 OdinSamKit 获得中文标签。",
        _KIT_CONFIG,
    )

    @classmethod
    def INPUT_TYPES(cls):
        unet = nodes.UNETLoader.INPUT_TYPES()
        clip = nodes.CLIPLoader.INPUT_TYPES()
        vae = nodes.VAELoader.INPUT_TYPES()
        # 设备在官方节点里是可选项。放进 required 才能排在 vae 前面，高级标记保持不变。
        required = {
            "unet_name": _official_widget(unet, "unet_name"),
            "weight_dtype": _official_widget(unet, "weight_dtype"),
            "clip_name": _official_widget(clip, "clip_name"),
            "type": _official_widget(clip, "type"),
            "device": _official_widget(clip, "device"),
            "vae_name": _official_widget(vae, "vae_name"),
        }
        return {"required": required}

    def load(self, unet_name, weight_dtype, clip_name, type, vae_name, device="default"):
        model = nodes.UNETLoader().load_unet(unet_name, weight_dtype)[0]
        clip_model = nodes.CLIPLoader().load_clip(clip_name, type, device)[0]
        vae = nodes.VAELoader().load_vae(vae_name)[0]
        return (model, clip_model, vae)


NODE_CLASS_MAPPINGS = {"ModelLoad": ModelLoad}
NODE_DISPLAY_NAME_MAPPINGS = {"ModelLoad": "模型加载 (OdinSam)"}
