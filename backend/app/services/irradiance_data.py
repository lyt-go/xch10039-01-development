"""辐照数据领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class IrradianceDataService(BaseModuleService):
    MODULE = "irradiance_data"
    ENTITY = "辐照记录"
    OPERATION_TERM = "数据校验"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "电站编号", "水平辐照", "倾斜辐照", "环境温度", "风速", "采集时间", "备注说明"]
    REQUIRED_FIELDS = ["记录编号", "电站编号", "水平辐照"]
    STATUS_ORDER = ["已采集", "已校验", "数据异常", "已补录"]
    ACTION_RULES = {"数据校验": "已校验", "标记异常": "数据异常", "补录数据": "已补录"}
    NEGATIVE_ACTIONS = []
