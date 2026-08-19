# -*- coding: utf-8 -*-
"""短期记忆：会话内的对话历史管理。"""


class ShortTermMemory:
    def __init__(self, system_prompt: str):
        self._messages = [{"role": "system", "content": system_prompt}]

    def add_user(self, text: str):
        self._messages.append({"role": "user", "content": text})

    def add_assistant(self, content, tool_calls=None):
        msg = {"role": "assistant", "content": content}
        if tool_calls:
            msg["tool_calls"] = tool_calls
        self._messages.append(msg)

    def add_tool(self, tool_call_id: str, content: str):
        self._messages.append(
            {"role": "tool", "tool_call_id": tool_call_id, "content": content}
        )

    def pop(self):
        """回滚最后一条用户消息（请求失败时用）。"""
        self._messages.pop()

    def messages(self) -> list[dict]:
        return self._messages