# -*- coding: utf-8 -*-
"""LLM 客户端封装：只负责"怎么调模型"，不关心对话流程。"""

from openai import OpenAI

import config
from core.prompts import SYSTEM_PROMPT


def create_client() -> OpenAI:
    """创建 DeepSeek 客户端（OpenAI 兼容格式）。"""
    if not config.API_KEY:
        raise RuntimeError(
            "未检测到 DEEPSEEK_API_KEY 环境变量。\n"
            "请检查项目根目录的 .env 文件或环境变量设置。"
        )
    return OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL)


def chat_stream(client: OpenAI, messages: list[dict], tools: list[dict] | None = None):
    """流式调用模型，返回 (回复文本, tool_calls列表)。

    messages: 完整对话历史（含 system / user / assistant）。
    tools: 工具 schema 清单（来自 core.tools.get_schemas），为 None 时不启用工具。
    tool_calls 非空时表示模型请求调用工具，此时文本通常为空。
    抛出的异常由调用方（agent）处理。
    """
    kwargs = dict(model=config.MODEL, messages=messages, stream=True)
    if tools:
        kwargs["tools"] = tools

    stream = client.chat.completions.create(**kwargs)

    reply = ""
    tool_calls = []  # [{id, name, arguments}]，流式分片按 index 拼接
    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta and delta.content:
            reply += delta.content
            print(delta.content, end="", flush=True)
        if delta and delta.tool_calls:
            for tc in delta.tool_calls:
                while len(tool_calls) <= tc.index:
                    tool_calls.append({"id": "", "name": "", "arguments": ""})
                if tc.id:
                    tool_calls[tc.index]["id"] = tc.id
                if tc.function and tc.function.name:
                    tool_calls[tc.index]["name"] = tc.function.name
                if tc.function and tc.function.arguments:
                    tool_calls[tc.index]["arguments"] += tc.function.arguments
    if reply:
        print()  # 换行
    return reply, tool_calls


def initial_messages() -> list[dict]:
    """新会话的初始历史（仅 system prompt）。"""
    return [{"role": "system", "content": SYSTEM_PROMPT}]
