# -*- coding: utf-8 -*-
"""tools 包入口：导入 builtin 触发注册，并对外暴露统一接口。

agent.py 只需要 from core.tools import get_schemas, execute
"""

from core.tools import builtin  # noqa: F401  导入即触发所有内置工具注册
from core.tools.registry import TOOLS, execute, get_schemas, register
