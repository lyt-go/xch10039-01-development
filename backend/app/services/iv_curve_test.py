"""IV曲线测试领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class IvCurveTestService(BaseModuleService):
    MODULE = "iv_curve_test"
    ENTITY = "测试记录"
    OPERATION_TERM = "提交测试"
    ACTION_HOLD = None
    LIST_FIELDS = ["测试编号", "组串编号", "开路电压", "短路电流", "填充因子", "串联电阻", "测试人", "测试日期"]
    REQUIRED_FIELDS = ["测试编号", "组串编号", "开路电压"]
    STATUS_ORDER = ["待测试", "性能正常", "性能衰减", "需更换"]
    ACTION_RULES = {"提交测试": "性能正常", "确认正常": "性能衰减", "标记更换": "需更换"}
    NEGATIVE_ACTIONS = []
