"""汇流箱领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class CombinerBoxService(BaseModuleService):
    MODULE = "combiner_box"
    ENTITY = "汇流箱档案"
    OPERATION_TERM = "提交巡检"
    ACTION_HOLD = None
    LIST_FIELDS = ["设备编号", "所属阵列", "输入路数", "总电流", "防雷状态", "巡检日期", "巡检人", "备注说明"]
    REQUIRED_FIELDS = ["设备编号", "所属阵列", "输入路数"]
    STATUS_ORDER = ["待巡检", "运行正常", "电流异常", "已维修"]
    ACTION_RULES = {"提交巡检": "运行正常", "标记异常": "电流异常", "完成维修": "已维修"}
    NEGATIVE_ACTIONS = []
