"""箱变设备领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TransformerService(BaseModuleService):
    MODULE = "transformer"
    ENTITY = "箱变档案"
    OPERATION_TERM = "提交巡检"
    ACTION_HOLD = None
    LIST_FIELDS = ["设备编号", "所属电站", "额定容量", "高压侧电压", "低压侧电压", "油温读数", "巡检人", "巡检日期"]
    REQUIRED_FIELDS = ["设备编号", "所属电站", "额定容量"]
    STATUS_ORDER = ["待巡检", "运行正常", "温度告警", "已检修"]
    ACTION_RULES = {"提交巡检": "运行正常", "标记告警": "温度告警", "完成检修": "已检修"}
    NEGATIVE_ACTIONS = []
