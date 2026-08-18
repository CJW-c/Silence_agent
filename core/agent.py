# -*- coding: utf-8 -*-
"""Agent 主循环：编排对话流程，不关心模型调用细节。

后续加记忆/RAG/工具时，在本模块的编排流程里插入对应环节即可。
"""

from openai import OpenAI

from core import llm
from core.tools import execute, get_schemas


def run_conversation(client: OpenAI) -> None:
    """运行一次完整会话，直到用户退出。

    会话内历史仅保存在内存中（后续可替换为 memory/short_term.py）。
    """
    messages = llm.initial_messages()

    print("=" * 40)
    print("  简易 AI 对话助手 (DeepSeek)")
    print("  输入 exit 或 quit 退出，输入 reset 重置对话")
    print("=" * 40)

    while True:
        try:
            user_input = input("\n你: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见！")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            print("再见！")
            break
        if user_input.lower() == "reset":
            messages = llm.initial_messages()
            print("（对话已重置）")
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            # 工具循环：模型可能连续调用多个工具，直到给出纯文字回复
            while True:
                reply, tool_calls = llm.chat_stream(client, messages, tools=get_schemas())
                if not tool_calls:
                    messages.append({"role": "assistant", "content": reply})
                    break

                # 先把模型的工具调用请求以 assistant 身份回填进历史
                # （否则后续 role="tool" 消息会因找不到对应调用而报错）
                messages.append({
                    "role": "assistant",
                    "content": reply or None,
                    "tool_calls": [
                        {
                            "id": tc["id"],
                            "type": "function",
                            "function": {"name": tc["name"], "arguments": tc["arguments"]},
                        }
                        for tc in tool_calls
                    ],
                })

                # 执行每个工具调用，把结果以 role="tool" 回传
                for tc in tool_calls:
                    print(f"  [调用工具] {tc['name']}({tc['arguments']})")
                    result = execute(tc["name"], tc["arguments"])
                    print(f"  [工具结果] {result}")
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc["id"],
                        "content": result,
                    })
                # 带着工具结果继续循环，让模型生成最终回复
        except Exception as e:
            print(f"\n[请求出错] {e}")
            # 移除刚才未得到回复的用户消息，避免历史错乱
            messages.pop()
