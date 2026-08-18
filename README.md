# silence_agent - 简易 AI 对话助手

基于 DeepSeek API 的命令行对话助手，无长期记忆、无 RAG，只保留当前会话内的上下文。

## 项目结构

```
silence_agent/
├── main.py              # 入口：初始化客户端，启动会话
├── config.py            # 集中配置（API key、模型、数据目录）
├── core/                # 核心调度层
│   ├── agent.py         # Agent 主循环：编排对话流程
│   ├── llm.py           # LLM 客户端封装（DeepSeek 调用、流式输出）
│   └── prompts.py       # 系统 prompt 与模板
├── data/                # 运行时数据（后续记忆/向量库的存储位置）
└── requirements.txt
```

## 使用方法

1. 安装依赖（已装可跳过）：

   ```bash
   pip3 install -r requirements.txt
   ```

2. 设置 API Key（去 https://platform.deepseek.com 申请）：

   ```bash
   export DEEPSEEK_API_KEY="你的key"
   ```

3. 启动对话（注意：必须在项目根目录运行）：

   ```bash
   python3 main.py
   ```

## 命令

- `exit` / `quit`：退出程序
- `reset`：清空当前对话，重新开始

## 修改配置

- `config.py`：`MODEL` 默认 `deepseek-chat`，可改为 `deepseek-reasoner`（推理模型）
- `core/prompts.py`：`SYSTEM_PROMPT` 助手人设/回复风格

## 后续演进计划

1. ✅ 第一步：拆分 config + core 分层（本次重构）
2. ⬜ 第二步：加 `tools/` 工具调用（function calling）
3. ⬜ 第三步：加 `memory/` 记忆模块（先 SQLite）
4. ⬜ 第四步：加 `rag/` 检索增强（embedding + 向量库）
5. ⬜ 第五步：加 `mcp/` 接入外部工具
