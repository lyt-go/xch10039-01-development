"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.station_register import StationRegisterService
from app.services.inverter_device import InverterDeviceService
from app.services.pv_string import PvStringService
from app.services.power_generation import PowerGenerationService
from app.services.irradiance_data import IrradianceDataService
from app.services.combiner_box import CombinerBoxService
from app.services.transformer import TransformerService
from app.services.iv_curve_test import IvCurveTestService
from app.services.thermal_image import ThermalImageService
from app.services.soiling_monitor import SoilingMonitorService
from app.services.maintenance_task import MaintenanceTaskService
from app.services.replacement_part import ReplacementPartService
from app.services.grid_connection import GridConnectionService
from app.services.pr_analysis import PrAnalysisService
from app.services.alarm_config import AlarmConfigService
from app.services.tracker_system import TrackerSystemService
from app.services.meter_reading import MeterReadingService
from app.services.ground_resistance import GroundResistanceService
from app.services.energy_report import EnergyReportService
from app.services.battery_storage import BatteryStorageService

SERVICES: dict[str, BaseModuleService] = {
    "station_register": StationRegisterService(),
    "inverter_device": InverterDeviceService(),
    "pv_string": PvStringService(),
    "power_generation": PowerGenerationService(),
    "irradiance_data": IrradianceDataService(),
    "combiner_box": CombinerBoxService(),
    "transformer": TransformerService(),
    "iv_curve_test": IvCurveTestService(),
    "thermal_image": ThermalImageService(),
    "soiling_monitor": SoilingMonitorService(),
    "maintenance_task": MaintenanceTaskService(),
    "replacement_part": ReplacementPartService(),
    "grid_connection": GridConnectionService(),
    "pr_analysis": PrAnalysisService(),
    "alarm_config": AlarmConfigService(),
    "tracker_system": TrackerSystemService(),
    "meter_reading": MeterReadingService(),
    "ground_resistance": GroundResistanceService(),
    "energy_report": EnergyReportService(),
    "battery_storage": BatteryStorageService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
