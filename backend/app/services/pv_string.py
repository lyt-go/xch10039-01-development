"""组串管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PvStringService(BaseModuleService):
    MODULE = "pv_string"
    ENTITY = "组串档案"
    OPERATION_TERM = "确认组串"
    ACTION_HOLD = None
    LIST_FIELDS = ["组串编号", "所属阵列", "组件数量", "额定功率", "倾角", "安装日期", "责任人", "备注说明"]
    REQUIRED_FIELDS = ["组串编号", "所属阵列", "组件数量"]
    STATUS_ORDER = ["待确认", "运行正常", "发电异常", "已停运"]
    ACTION_RULES = {"确认组串": "运行正常", "标记异常": "发电异常", "停运组串": "已停运"}
    NEGATIVE_ACTIONS = []
