"""关口表领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class MeterReadingService(BaseModuleService):
    MODULE = "meter_reading"
    ENTITY = "表计记录"
    OPERATION_TERM = "提交抄录"
    ACTION_HOLD = None
    LIST_FIELDS = ["表计编号", "所属电站", "正向有功", "反向有功", "电表读数", "抄表日期", "抄表人", "备注说明"]
    REQUIRED_FIELDS = ["表计编号", "所属电站", "正向有功"]
    STATUS_ORDER = ["待抄表", "已抄录", "数据异常", "已核查"]
    ACTION_RULES = {"提交抄录": "已抄录", "标记异常": "数据异常", "核查完成": "已核查"}
    NEGATIVE_ACTIONS = []
