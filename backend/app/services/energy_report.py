"""电量报表领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class EnergyReportService(BaseModuleService):
    MODULE = "energy_report"
    ENTITY = "报表记录"
    OPERATION_TERM = "提交审核"
    ACTION_HOLD = None
    LIST_FIELDS = ["报表编号", "电站编号", "统计周期", "上网电量", "自发自用", "等效小时", "编制人", "编制日期"]
    REQUIRED_FIELDS = ["报表编号", "电站编号", "统计周期"]
    STATUS_ORDER = ["编制中", "已提交", "已审核", "已归档"]
    ACTION_RULES = {"提交审核": "已提交", "审核通过": "已审核", "归档报表": "已归档"}
    NEGATIVE_ACTIONS = []
