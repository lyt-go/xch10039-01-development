"""储能系统领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class BatteryStorageService(BaseModuleService):
    MODULE = "battery_storage"
    ENTITY = "储能记录"
    OPERATION_TERM = "提交巡检"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "储能编号", "额定容量", "SOC状态", "充放功率", "电芯温度", "巡检人", "巡检日期"]
    REQUIRED_FIELDS = ["记录编号", "储能编号", "额定容量"]
    STATUS_ORDER = ["待巡检", "运行正常", "SOC异常", "已维护"]
    ACTION_RULES = {"提交巡检": "运行正常", "标记异常": "SOC异常", "完成维护": "已维护"}
    NEGATIVE_ACTIONS = []
