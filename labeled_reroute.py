# 支持任意类型的通配符类型
class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False

ANY = AnyType("*")


class LabeledReroute:
    """
    带标签的 Reroute 节点，可以显示自定义标签名称
    用于整理工作流连接线并提供清晰的数据流标识
    """

    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "label": ("STRING", {
                    "default": "数据传递",
                    "multiline": False
                }),
            },
            "optional": {
                "value": (ANY, {}),
            }
        }

    RETURN_TYPES = (ANY,)
    RETURN_NAMES = ("output",)
    FUNCTION = "reroute"
    CATEGORY = "utils"

    def reroute(self, label, value=None):
        """
        简单地传递输入值到输出
        label 参数仅用于在 UI 中显示，不影响数据流
        """
        return (value,)


# 节点类映射
NODE_CLASS_MAPPINGS = {
    "LabeledReroute": LabeledReroute,
}

# 节点显示名称映射
NODE_DISPLAY_NAME_MAPPINGS = {
    "LabeledReroute": "标签路由 Labeled Reroute",
}
