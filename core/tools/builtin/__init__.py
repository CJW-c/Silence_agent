# -*- coding: utf-8 -*-
"""内置工具包：在此导入并注册所有工具。

新增工具的步骤：
1. 在本目录新建 xxx.py，写好 SCHEMA 和实现函数
2. 在下方 import 并 register()，即自动生效
"""

from core.tools.builtin.current_time import SCHEMA as TIME_SCHEMA, get_current_time
from core.tools.builtin.weather import SCHEMA as WEATHER_SCHEMA, get_weather
from core.tools.registry import register
from core.tools.builtin.save_memory import SCHEMA as SAVE_MEMORY, save_memory

register(TIME_SCHEMA, get_current_time)
register(WEATHER_SCHEMA, get_weather)
register(SAVE_MEMORY, save_memory)
