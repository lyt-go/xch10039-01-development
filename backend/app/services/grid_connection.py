"""并网点领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class GridConnectionService(BaseModuleService):
    MODULE = "grid_connection"
    ENTITY = "并网记录"
    OPERATION_TERM = "确认正常"
    ACTION_HOLD = None
    LIST_FIELDS = ["并网点编号", "所属电站", "接入电压", "有功功率", "无功功率", "功率因数", "记录人", "记录时间"]
    REQUIRED_FIELDS = ["并网点编号", "所属电站", "接入电压"]
    STATUS_ORDER = ["已监测", "参数正常", "功率超限", "已调整"]
    ACTION_RULES = {"确认正常": "参数正常", "标记超限": "功率超限", "调整完成": "已调整"}
    NEGATIVE_ACTIONS = []
