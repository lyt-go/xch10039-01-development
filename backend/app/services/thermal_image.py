"""红外热斑领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ThermalImageService(BaseModuleService):
    MODULE = "thermal_image"
    ENTITY = "热斑记录"
    OPERATION_TERM = "确认轻微"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "组串编号", "热斑温度", "热斑面积", "热斑等级", "影像编号", "检测人", "检测日期"]
    REQUIRED_FIELDS = ["记录编号", "组串编号", "热斑温度"]
    STATUS_ORDER = ["已检测", "热斑轻微", "热斑严重", "已处置"]
    ACTION_RULES = {"确认轻微": "热斑轻微", "标记严重": "热斑严重", "处置完成": "已处置"}
    NEGATIVE_ACTIONS = []
