"""PR分析领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PrAnalysisService(BaseModuleService):
    MODULE = "pr_analysis"
    ENTITY = "PR记录"
    OPERATION_TERM = "确认正常"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "电站编号", "理论发电量", "实际发电量", "PR值", "分析周期", "分析人", "分析时间"]
    REQUIRED_FIELDS = ["记录编号", "电站编号", "理论发电量"]
    STATUS_ORDER = ["已计算", "PR正常", "PR偏低", "已分析"]
    ACTION_RULES = {"确认正常": "PR正常", "深度分析": "PR偏低", "生成报告": "已分析"}
    NEGATIVE_ACTIONS = []
