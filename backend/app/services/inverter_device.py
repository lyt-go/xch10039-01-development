"""逆变器管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class InverterDeviceService(BaseModuleService):
    MODULE = "inverter_device"
    ENTITY = "逆变器档案"
    OPERATION_TERM = "确认投运"
    ACTION_HOLD = None
    LIST_FIELDS = ["设备编号", "所属电站", "额定功率", "MPPT路数", "转换效率", "投运日期", "责任人", "备注说明"]
    REQUIRED_FIELDS = ["设备编号", "所属电站", "额定功率"]
    STATUS_ORDER = ["待投运", "运行中", "降额运行", "已停机"]
    ACTION_RULES = {"确认投运": "运行中", "标记降额": "降额运行", "停机维修": "已停机"}
    NEGATIVE_ACTIONS = []
