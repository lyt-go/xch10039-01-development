"""积灰监测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SoilingMonitorService(BaseModuleService):
    MODULE = "soiling_monitor"
    ENTITY = "积灰记录"
    OPERATION_TERM = "确认正常"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "组串编号", "积灰程度", "发电损失", "上次清洗", "清洁建议", "记录人", "记录时间"]
    REQUIRED_FIELDS = ["记录编号", "组串编号", "积灰程度"]
    STATUS_ORDER = ["已分析", "无需清洗", "建议清洗", "已清洗"]
    ACTION_RULES = {"确认正常": "无需清洗", "安排清洗": "建议清洗", "完成清洗": "已清洗"}
    NEGATIVE_ACTIONS = []
