"""替换部件领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ReplacementPartService(BaseModuleService):
    MODULE = "replacement_part"
    ENTITY = "部件档案"
    OPERATION_TERM = "补充采购"
    ACTION_HOLD = None
    LIST_FIELDS = ["部件编号", "部件名称", "适用设备", "现有数量", "安全线", "单价", "存放位置", "备注说明"]
    REQUIRED_FIELDS = ["部件编号", "部件名称", "适用设备"]
    STATUS_ORDER = ["供应充足", "低于安全线", "已采购", "已领用"]
    ACTION_RULES = {"补充采购": "供应充足", "领用登记": "已采购", "标记缺货": "已领用"}
    NEGATIVE_ACTIONS = []
