"""跨模块关联查询API路由：贯通光伏运维业务数据链路。"""
from __future__ import annotations

from fastapi import APIRouter, Query

from app.services.cross_module import cross_service

router = APIRouter(prefix="/api/cross", tags=["跨模块关联"])


@router.get("")
def list_cross_links():
    """列出全部跨模块数据链路。"""
    return cross_service.all_cross_links()


@router.get("/string-power-chain")
def string_power_chain(string_id: str = Query(default="PV_S-0001", description="组串编号")):
    """组串发电数据 -> 逆变器 -> 电站 数据链。"""
    return cross_service.string_power_chain(string_id)


@router.get("/all-string-power-chains")
def all_string_power_chains():
    """全部组串-逆变器-电站链路汇总。"""
    return cross_service.all_string_power_chains()


@router.get("/iv-to-abnormal-strings")
def iv_to_abnormal_strings():
    """IV曲线测试 -> 异常组串 数据链。"""
    return cross_service.iv_test_to_abnormal_strings()


@router.get("/thermal-to-string-parts")
def thermal_to_string_and_parts():
    """红外热斑检测 -> 组串 -> 替换部件 数据链。"""
    return cross_service.thermal_to_string_and_parts()


@router.get("/pr-to-power-irradiance")
def pr_to_power_and_irradiance():
    """PR分析 -> 发电数据 + 辐照数据 数据链。"""
    return cross_service.pr_analysis_to_power_and_irradiance()


@router.get("/soiling-to-loss-cleaning")
def soiling_to_loss_and_cleaning():
    """积灰监测 -> 发电损失 -> 清洗安排 数据链。"""
    return cross_service.soiling_to_loss_and_cleaning()


@router.get("/combiner-to-array-strings")
def combiner_to_array_strings():
    """汇流箱 -> 所属阵列组串 数据链。"""
    return cross_service.combiner_to_array_strings()


@router.get("/maintenance-to-diagnostics")
def maintenance_to_diagnostics():
    """维护任务 -> 热斑检测/IV测试 -> 部件替换 数据链。"""
    return cross_service.maintenance_to_diagnostics()


@router.get("/power-abnormal-to-alarms")
def power_abnormal_to_alarms():
    """发电数据异常 -> 告警配置联动 数据链。"""
    return cross_service.power_abnormal_to_alarms()


@router.get("/grid-to-station-storage")
def grid_to_station_and_storage():
    """并网点 -> 电站设备 + 储能系统 数据链。"""
    return cross_service.grid_to_station_and_storage()


@router.get("/energy-report-to-power-meter")
def energy_report_to_power_and_meter():
    """电量报表 -> 发电数据 + 关口表核对 数据链。"""
    return cross_service.energy_report_to_power_and_meter()


@router.get("/storage-soc-to-inverter")
def storage_soc_to_inverter():
    """储能SOC状态 -> 逆变器运行关联 数据链。"""
    return cross_service.storage_soc_to_inverter()


@router.get("/meter-to-grid-check")
def meter_to_grid_power_check():
    """关口表读数 -> 并网点功率校验 数据链。"""
    return cross_service.meter_to_grid_power_check()


@router.get("/tracker-to-string-efficiency")
def tracker_to_string_efficiency():
    """跟踪系统精度 -> 组串发电效率 数据链。"""
    return cross_service.tracker_to_string_efficiency()


@router.get("/transformer-to-station-pr")
def transformer_to_station_pr():
    """箱变设备油温 -> 电站PR分析 数据链。"""
    return cross_service.transformer_to_station_pr()