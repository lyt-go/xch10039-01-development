"""电站档案领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class StationRegisterService(BaseModuleService):
    MODULE = "station_register"
    ENTITY = "电站档案"
    OPERATION_TERM = "确认建档"
    ACTION_HOLD = None
    LIST_FIELDS = ["电站编号", "电站名称", "装机容量", "并网日期", "占地面积", "所在地区", "负责人", "备注说明"]
    REQUIRED_FIELDS = ["电站编号", "电站名称", "装机容量"]
    STATUS_ORDER = ["待建档", "运行中", "停运检修", "已退役"]
    ACTION_RULES = {"确认建档": "运行中", "停运检修": "停运检修", "退役电站": "已退役"}
    NEGATIVE_ACTIONS = []
