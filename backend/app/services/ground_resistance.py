"""接地检测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class GroundResistanceService(BaseModuleService):
    MODULE = "ground_resistance"
    ENTITY = "接地记录"
    OPERATION_TERM = "提交测试"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "电站编号", "接地电阻", "测试点位置", "土壤电阻率", "标准值", "测试人", "测试日期"]
    REQUIRED_FIELDS = ["记录编号", "电站编号", "接地电阻"]
    STATUS_ORDER = ["待测试", "接地合格", "接地超标", "已整改"]
    ACTION_RULES = {"提交测试": "接地合格", "标记超标": "接地超标", "完成整改": "已整改"}
    NEGATIVE_ACTIONS = []
