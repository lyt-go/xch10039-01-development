"""告警配置领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AlarmConfigService(BaseModuleService):
    MODULE = "alarm_config"
    ENTITY = "告警规则"
    OPERATION_TERM = "确认生效"
    ACTION_HOLD = None
    LIST_FIELDS = ["规则编号", "监测指标", "告警阈值", "告警级别", "通知对象", "生效状态", "配置人", "更新时间"]
    REQUIRED_FIELDS = ["规则编号", "监测指标", "告警阈值"]
    STATUS_ORDER = ["待生效", "已生效", "已暂停", "已删除"]
    ACTION_RULES = {"确认生效": "已生效", "暂停规则": "已暂停", "删除规则": "已删除"}
    NEGATIVE_ACTIONS = []
