"""发电数据领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PowerGenerationService(BaseModuleService):
    MODULE = "power_generation"
    ENTITY = "发电记录"
    OPERATION_TERM = "确认正常"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "组串编号", "发电功率", "日发电量", "累计发电量", "采集时间", "记录人", "备注说明"]
    REQUIRED_FIELDS = ["记录编号", "组串编号", "发电功率"]
    STATUS_ORDER = ["已采集", "数据正常", "衰减告警", "已核查"]
    ACTION_RULES = {"确认正常": "数据正常", "标记衰减": "衰减告警", "核查完成": "已核查"}
    NEGATIVE_ACTIONS = []
