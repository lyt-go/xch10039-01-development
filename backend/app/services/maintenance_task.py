"""维护任务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class MaintenanceTaskService(BaseModuleService):
    MODULE = "maintenance_task"
    ENTITY = "任务记录"
    OPERATION_TERM = "接单维修"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务编号", "对应设备", "故障描述", "维修措施", "更换备件", "维修人", "完成时间", "备注说明"]
    REQUIRED_FIELDS = ["任务编号", "对应设备", "故障描述"]
    STATUS_ORDER = ["待接单", "维修中", "待验收", "已验收"]
    ACTION_RULES = {"接单维修": "维修中", "完工报告": "待验收", "验收通过": "已验收"}
    NEGATIVE_ACTIONS = []
