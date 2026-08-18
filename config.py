# -*- coding: utf-8 -*-
"""集中管理配置：API、模型、系统人设。"""

import os
from dotenv import load_dotenv
# ---- API ----
load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com"
MODEL = "deepseek-chat"  # 对话模型；推理模型可改为 "deepseek-reasoner"

# ---- 数据目录（记忆、向量库等后续模块的存储位置）----
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

# ---- 运行时数据目录（gitignore 掉）----
def ensure_data_dirs():
    """确保 data/ 及其子目录存在，后续模块按需扩展。"""
    os.makedirs(DATA_DIR, exist_ok=True)
