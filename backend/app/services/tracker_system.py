"""跟踪系统领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TrackerSystemService(BaseModuleService):
    MODULE = "tracker_system"
    ENTITY = "跟踪记录"
    OPERATION_TERM = "提交巡检"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "跟踪器编号", "当前倾角", "方位角", "跟踪精度", "电机状态", "巡检人", "巡检日期"]
    REQUIRED_FIELDS = ["记录编号", "跟踪器编号", "当前倾角"]
    STATUS_ORDER = ["待巡检", "跟踪正常", "跟踪异常", "已修复"]
    ACTION_RULES = {"提交巡检": "跟踪正常", "标记异常": "跟踪异常", "完成修复": "已修复"}
    NEGATIVE_ACTIONS = []
