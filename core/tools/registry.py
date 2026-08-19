import json

TOOLS = {}

"""
工具注册
"""
def register(schema: dict, func):
    """schema 是 OpenAI tools 格式的函数定义，func 是本地实现。"""
    TOOLS[schema["function"]["name"]] = {"schema": schema, "func": func}


def get_schemas() -> list[dict]:
    """给模型看的工具清单。"""
    return [t["schema"] for t in TOOLS.values()]


def execute(name: str, arguments_json: str) -> str:
    """按名字执行工具，返回字符串结果（出错也返回错误信息，让模型自己处理）。"""
    tool = TOOLS.get(name)
    if not tool:
        return f"错误：未知工具 {name}"
    try:
        args = json.loads(arguments_json or "{}")
        return str(tool["func"](**args))
    except Exception as e:
        return f"工具执行出错：{e}"
