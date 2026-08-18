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
            "请先运行：export DEEPSEEK_API_KEY=\"你的key\""
        )
    return OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL)


def chat_stream(client: OpenAI, messages: list[dict]) -> str:
    """流式调用模型，逐字打印并返回完整回复。

    messages: 完整对话历史（含 system / user / assistant）。
    抛出的异常由调用方（agent）处理。
    """
    stream = client.chat.completions.create(
        model=config.MODEL,
        messages=messages,
        stream=True,
    )
    print("AI: ", end="", flush=True)
    reply = ""
    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta and delta.content:
            reply += delta.content
            print(delta.content, end="", flush=True)
    print()  # 换行
    return reply


def initial_messages() -> list[dict]:
    """新会话的初始历史（仅 system prompt）。"""
    return [{"role": "system", "content": SYSTEM_PROMPT}]
