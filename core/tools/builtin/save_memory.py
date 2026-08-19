"""记忆工具：让模型自己决定把什么存入长期记忆。"""

from core.memory import long_term

SCHEMA = {
      "type": "function",
      "function": {
          "name": "save_memory",
          "description": (
              "把关于用户的重要信息保存到长期记忆，下次对话仍然有效。"
              "用于保存用户的偏好、事实性信息（如名字、职业、喜好），"
              "不要保存随意的闲聊内容。"
          ),
          "parameters": {
              "type": "object",
              "properties": {
                  "content": {
                      "type": "string",
                      "description": "要记住的内容，一句话，如 '用户叫小明，喜欢Python'",
                  },
              },
              "required": ["content"],
          },
      },
  }

def save_memory(content: str) -> str:
    return long_term.save(content)