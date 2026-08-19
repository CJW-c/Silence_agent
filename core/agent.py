# -*- coding: utf-8 -*-
"""Agent 主循环：编排对话流程，不关心模型调用细节。

后续加 RAG 时，在本模块的编排流程里插入对应环节即可。
"""

from openai import OpenAI

from core import llm
from core.memory import ShortTermMemory, load_recent
from core.prompts import SYSTEM_PROMPT
from core.tools import execute, get_schemas


def _build_system_prompt() -> str:
    """系统提示 + 注入长期记忆。"""
    memories = load_recent()
    if not memories:
        return SYSTEM_PROMPT
    memory_text = "\n".join(f"- {m}" for m in memories)
    return (
        f"{SYSTEM_PROMPT}\n\n"
        f"以下是你在之前的对话中记住的关于用户的信息：\n{memory_text}"
    )


def run_conversation(client: OpenAI) -> None:
    """运行一次完整会话，直到用户退出。

    短期记忆由 ShortTermMemory 管理，长期记忆经 system prompt 注入。
    """
    memory = ShortTermMemory(_build_system_prompt())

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
            memory = ShortTermMemory(_build_system_prompt())
            print("（对话已重置）")
            continue

        memory.add_user(user_input)

        try:
            # 工具循环：模型可能连续调用多个工具，直到给出纯文字回复
            while True:
                reply, tool_calls = llm.chat_stream(
                    client, memory.messages(), tools=get_schemas()
                )
                if not tool_calls:
                    memory.add_assistant(reply)
                    break

                # 先把模型的工具调用请求以 assistant 身份回填进历史
                # （否则后续 role="tool" 消息会因找不到对应调用而报错）
                memory.add_assistant(
                    reply or None,
                    tool_calls=[
                        {
                            "id": tc["id"],
                            "type": "function",
                            "function": {
                                "name": tc["name"],
                                "arguments": tc["arguments"],
                            },
                        }
                        for tc in tool_calls
                    ],
                )

                # 执行每个工具调用，把结果以 role="tool" 回传
                for tc in tool_calls:
                    print(f"  [调用工具] {tc['name']}({tc['arguments']})")
                    result = execute(tc["name"], tc["arguments"])
                    print(f"  [工具结果] {result}")
                    memory.add_tool(tc["id"], result)
                # 带着工具结果继续循环，让模型生成最终回复
        except Exception as e:
            print(f"\n[请求出错] {e}")
            # 移除刚才未得到回复的用户消息，避免历史错乱
            memory.pop()
