# -*- coding: utf-8 -*-
"""入口：只做初始化和调度，对话逻辑在 core/agent.py。"""

from core import agent, llm


def main():
    try:
        client = llm.create_client()
    except RuntimeError as e:
        print(f"错误：{e}")
        raise SystemExit(1)

    agent.run_conversation(client)


if __name__ == "__main__":
    main()
