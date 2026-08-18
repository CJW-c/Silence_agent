import datetime
SCHEMA = {
    "type": "function",
    "function": {
        "name": "get_current_time",
        "description": "获取当前的本地日期和时间",
        "parameters": {
            "type": "object",
            "properties": {
               "timezone_note": {"type": "string", "description": "可选备注,留空即可"}
            },
            "required":[],
        },
    },
}

def get_current_time(**kwargs) -> str:
    now = datetime.datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")