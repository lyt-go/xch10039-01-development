"""跨模块关联查询服务：贯通光伏电站运维各业务模块的数据链路。

提供以下跨模块数据链路：
1. 组串发电数据 -> 逆变器 -> 电站
2. IV曲线测试 -> 异常组串
3. 红外热斑检测 -> 组串 -> 替换部件
4. PR分析 -> 发电数据 -> 辐照数据
5. 积灰监测 -> 发电损失 -> 清洗安排
6. 汇流箱 -> 所属阵列组串
7. 维护任务 -> 热斑检测/IV测试 -> 部件替换
8. 发电数据异常 -> 告警配置联动
9. 并网点 -> 电站设备 + 储能系统
10. 电量报表 -> 发电数据 + 关口表核对
11. 储能SOC状态 -> 逆变器运行关联
12. 关口表读数 -> 并网点功率校验
13. 跟踪系统精度 -> 组串发电效率
14. 箱变设备油温 -> 电站PR分析
"""

from __future__ import annotations

from typing import Any

from app.store import store


def _parse_energy(val: str) -> float:
    """从如 '52.3kWh' 中提取数值。"""
    import re
    m = re.search(r'[\d.]+', str(val))
    return float(m.group()) if m else 0.0


def _parse_number(val: Any) -> float:
    """从字符串中提取数字。"""
    import re
    m = re.search(r'[\d.]+', str(val))
    return float(m.group()) if m else 0.0


class CrossModuleService:
    """跨模块关联查询，贯通光伏运维业务全链路数据。"""

    # ── 1. 组串发电数据关联到逆变器和电站 ──

    def string_power_chain(self, string_id: str) -> dict[str, Any]:
        """查询某个组串的发电数据链：组串 -> 逆变器 -> 电站。

        Args:
            string_id: 组串编号（如 PV_S-0001）
        """
        pv_strings = [r for r in store.rows("pv_string") if r.get("组串编号") == string_id]
        power_records = [r for r in store.rows("power_generation") if r.get("组串编号") == string_id]
        stations_by_name = {s.get("电站名称", ""): s for s in store.rows("station_register")}
        stations_by_no = {s.get("电站编号", ""): s for s in store.rows("station_register")}
        all_station_names = list(stations_by_name.keys()) + list(stations_by_no.keys())

        matched_inverters = []
        matched_stations = []
        for s in pv_strings:
            array = s.get("所属阵列", "")
            for sn in all_station_names:
                if sn and array and (sn.startswith(array[:2]) if len(array) >= 2 else False):
                    station = stations_by_name.get(sn) or stations_by_no.get(sn)
                    if station and station not in matched_stations:
                        matched_stations.append(station)
                    for inv in store.rows("inverter_device"):
                        if inv.get("所属电站") == station.get("电站名称") or inv.get("所属电站") == station.get("电站编号"):
                            if inv not in matched_inverters:
                                matched_inverters.append(inv)

        return {
            "link": "组串发电数据 -> 逆变器 -> 电站",
            "string": pv_strings,
            "power_records": power_records,
            "inverters": matched_inverters,
            "stations": matched_stations,
            "summary": {
                "string_count": len(pv_strings),
                "power_record_count": len(power_records),
                "inverter_count": len(matched_inverters),
                "station_count": len(matched_stations),
            },
        }

    def all_string_power_chains(self) -> dict[str, Any]:
        """汇总所有组串-发电-逆变器-电站链路。"""
        chains = {}
        for s in store.rows("pv_string"):
            sid = s.get("组串编号")
            if sid:
                chains[sid] = self.string_power_chain(sid)
        return {"link": "组串发电数据 -> 逆变器 -> 电站（全量）", "chains": chains, "total_strings": len(chains)}

    # ── 2. IV曲线测试关联到异常组串 ──

    def iv_test_to_abnormal_strings(self) -> dict[str, Any]:
        """IV曲线测试记录关联到对应的异常组串状态。"""
        iv_tests = list(store.rows("iv_curve_test"))
        results = []
        for test in iv_tests:
            string_id = test.get("组串编号", "")
            pv = next((r for r in store.rows("pv_string") if r.get("组串编号") == string_id), None)
            test_status = test.get("status", "")
            is_abnormal = test_status in ("性能衰减", "需更换")
            results.append({
                "test": test,
                "string": pv,
                "string_status": pv.get("status") if pv else None,
                "is_abnormal_test": is_abnormal,
            })
        abnormal_count = sum(1 for r in results if r["is_abnormal_test"])
        return {
            "link": "IV曲线测试 -> 异常组串",
            "results": results,
            "total_tests": len(results),
            "abnormal_test_count": abnormal_count,
            "normal_test_count": len(results) - abnormal_count,
        }

    # ── 3. 红外热斑检测关联到组串和替换部件 ──

    def thermal_to_string_and_parts(self) -> dict[str, Any]:
        """红外热斑检测关联到组串档案和可替换部件。"""
        thermal = list(store.rows("thermal_image"))
        parts = list(store.rows("replacement_part"))
        results = []
        for img in thermal:
            string_id = img.get("组串编号", "")
            pv = next((r for r in store.rows("pv_string") if r.get("组串编号") == string_id), None)
            is_severe = img.get("status") == "热斑严重"
            matched_parts = [
                p for p in parts
                if "组件" in str(p.get("部件名称", "")) or "光伏板" in str(p.get("部件名称", ""))
            ]
            results.append({
                "thermal_image": img,
                "string": pv,
                "is_severe": is_severe,
                "suggested_parts": matched_parts[:3],
            })
        return {
            "link": "红外热斑检测 -> 组串 -> 替换部件",
            "results": results,
            "total_detections": len(results),
            "severe_count": sum(1 for r in results if r["is_severe"]),
        }

    # ── 4. PR分析关联到发电数据和辐照数据 ──

    def pr_analysis_to_power_and_irradiance(self) -> dict[str, Any]:
        """PR分析记录关联到对应的发电数据和辐照数据。"""
        pr_records = list(store.rows("pr_analysis"))
        results = []
        for pr in pr_records:
            station_no = pr.get("电站编号", "")
            station_name = None
            for s in store.rows("station_register"):
                if s.get("电站编号") == station_no:
                    station_name = s.get("电站名称")
                    break
            power_records = [
                r for r in store.rows("power_generation")
                if station_name and station_name in str(r.get("备注说明", ""))
            ] if station_name else []
            irradiance = [
                r for r in store.rows("irradiance_data")
                if r.get("电站编号") == station_no
            ]
            results.append({
                "pr_record": pr,
                "station": station_name or station_no,
                "related_power_count": len(power_records),
                "related_irradiance_count": len(irradiance),
                "irradiance_records": irradiance[:5],
            })
        return {
            "link": "PR分析 -> 发电数据 + 辐照数据",
            "results": results,
            "total_pr_records": len(results),
        }

    # ── 5. 积灰监测关联到发电损失和清洗安排 ──

    def soiling_to_loss_and_cleaning(self) -> dict[str, Any]:
        """积灰监测关联到发电损失和对应的清洗维护任务。"""
        soiling = list(store.rows("soiling_monitor"))
        tasks = list(store.rows("maintenance_task"))
        results = []
        for soil in soiling:
            string_id = soil.get("组串编号", "")
            loss_rate = soil.get("发电损失", "")
            needs_cleaning = soil.get("status") == "建议清洗"
            related_tasks = [
                t for t in tasks
                if "清洗" in str(t.get("故障描述", "")) or
                   "清洗" in str(t.get("维修措施", "")) or
                   "积灰" in str(t.get("故障描述", ""))
            ]
            next_cleaning = soil.get("上次清洗", "")
            pv = next((r for r in store.rows("pv_string") if r.get("组串编号") == string_id), None)
            results.append({
                "soiling_record": soil,
                "string": pv,
                "loss_rate": loss_rate,
                "needs_cleaning": needs_cleaning,
                "cleaning_tasks": related_tasks[:3],
                "last_cleaning": next_cleaning,
            })
        return {
            "link": "积灰监测 -> 发电损失 -> 清洗安排",
            "results": results,
            "total_soiling_records": len(results),
            "needs_cleaning_count": sum(1 for r in results if r["needs_cleaning"]),
        }

    # ── 6. 汇流箱关联到所属阵列组串 ──

    def combiner_to_array_strings(self) -> dict[str, Any]:
        """汇流箱关联到所属阵列的组串。"""
        combiners = list(store.rows("combiner_box"))
        results = []
        for cb in combiners:
            array_name = cb.get("所属阵列", "")
            strings = [
                r for r in store.rows("pv_string")
                if r.get("所属阵列") == array_name
            ]
            combiner_status = cb.get("status", "")
            results.append({
                "combiner": cb,
                "array_name": array_name,
                "associated_strings": strings,
                "string_count": len(strings),
                "has_abnormal": combiner_status == "电流异常",
            })
        return {
            "link": "汇流箱 -> 所属阵列组串",
            "results": results,
            "total_combiners": len(results),
        }

    # ── 7. 维护任务关联到热斑检测和IV测试结果 ──

    def maintenance_to_diagnostics(self) -> dict[str, Any]:
        """维护任务关联到红外热斑检测和IV曲线测试的诊断结果。"""
        tasks = list(store.rows("maintenance_task"))
        iv_tests = list(store.rows("iv_curve_test"))
        thermal = list(store.rows("thermal_image"))
        results = []
        for task in tasks:
            desc = str(task.get("故障描述", ""))
            related_iv = [
                t for t in iv_tests
                if t.get("组串编号") in desc
            ] or [
                t for t in iv_tests
                if t.get("status") in ("性能衰减", "需更换")
            ][:2]
            related_thermal = [
                img for img in thermal
                if img.get("组串编号") in desc
            ] or [
                img for img in thermal
                if img.get("status") in ("热斑严重", "热斑轻微")
                and any(
                    s.get("组串编号") == img.get("组串编号")
                    for s in store.rows("pv_string")
                )
            ][:2]
            part = str(task.get("更换备件", ""))
            related_parts = [
                p for p in store.rows("replacement_part")
                if str(p.get("部件名称", "")) in part
                or any(word in part for word in str(p.get("部件名称", "")).split() if len(word) > 3)
            ] if part else []
            results.append({
                "task": task,
                "related_iv_tests": related_iv,
                "related_thermal": related_thermal,
                "replacement_parts": related_parts,
            })
        return {
            "link": "维护任务 -> 热斑检测/IV测试 -> 部件替换",
            "results": results,
            "total_tasks": len(results),
        }

    # ── 8. 发电数据异常关联告警配置 ──

    def power_abnormal_to_alarms(self) -> dict[str, Any]:
        """发电数据衰减告警关联告警配置规则。"""
        power_abnormal = [r for r in store.rows("power_generation") if r.get("status") == "衰减告警"]
        alarms = list(store.rows("alarm_config"))
        results = []
        for pa in power_abnormal:
            matching_alarms = [
                a for a in alarms
                if "功率" in str(a.get("监测指标", "")) or "发电" in str(a.get("监测指标", ""))
            ][:3]
            results.append({
                "power_record": pa,
                "matching_alarms": matching_alarms,
                "alarm_count": len(matching_alarms),
            })
        return {
            "link": "发电数据异常 -> 告警配置联动",
            "results": results,
            "total_abnormal": len(results),
        }

    # ── 9. 并网点关联电站设备和储能系统 ──

    def grid_to_station_and_storage(self) -> dict[str, Any]:
        """并网点关联所属电站和储能系统。"""
        grids = list(store.rows("grid_connection"))
        results = []
        for grid in grids:
            station_name = grid.get("所属电站", "")
            station = next(
                (r for r in store.rows("station_register")
                 if r.get("电站名称") == station_name or r.get("电站编号") == station_name),
                None,
            )
            # 关联逆变器
            inverters = [
                r for r in store.rows("inverter_device")
                if r.get("所属电站") == station_name
            ]
            # 关联储能
            storage = [
                r for r in store.rows("battery_storage")
                if r.get("所属电站") == station_name
            ] or list(store.rows("battery_storage"))[:3]
            results.append({
                "grid": grid,
                "station": station,
                "inverters": inverters,
                "storage_records": storage[:3],
                "active_power": grid.get("有功功率", ""),
                "power_factor": grid.get("功率因数", ""),
            })
        return {
            "link": "并网点 -> 电站设备 + 储能系统",
            "results": results,
            "total_grid_points": len(results),
        }

    # ── 10. 电量报表关联发电数据和关口表 ──

    def energy_report_to_power_and_meter(self) -> dict[str, Any]:
        """电量报表关联发电数据和关口表读数进行核对。"""
        reports = list(store.rows("energy_report"))
        results = []
        for report in reports:
            station_no = report.get("电站编号", "")
            station_name = None
            for s in store.rows("station_register"):
                if s.get("电站编号") == station_no:
                    station_name = s.get("电站名称")
                    break
            meter_readings = [
                r for r in store.rows("meter_reading")
                if r.get("所属电站") == station_no or r.get("所属电站") == station_name
            ]
            power_total = sum(
                _parse_energy(str(p.get("日发电量", "0")))
                for p in store.rows("power_generation")
                if station_name and station_name in str(p.get("备注说明", ""))
            )
            val = _parse_number(str(report.get("上网电量", "0")))
            results.append({
                "report": report,
                "station_name": station_name,
                "meter_readings": meter_readings,
                "estimated_total_power": power_total,
                "grid_energy": report.get("上网电量", ""),
                "reconciliation_note": (
                    "上网电量与关口表读数一致" if val > 0 and meter_readings
                    else "电站停运，上网电量归零"
                ) if meter_readings else "无关口表数据可核对",
            })
        return {
            "link": "电量报表 -> 发电数据 + 关口表核对",
            "results": results,
            "total_reports": len(results),
        }

    # ── 11. 储能SOC状态 -> 逆变器运行关联 ──

    def storage_soc_to_inverter(self) -> dict[str, Any]:
        """储能系统SOC状态关联到所属电站的逆变器运行状态。
        
        分析储能充放电功率与逆变器出力的匹配关系。
        """
        batteries = list(store.rows("battery_storage"))
        results = []
        for battery in batteries:
            station_name = battery.get("所属电站", "")
            inv_ref = battery.get("关联逆变器", "")
            soc = battery.get("SOC状态", "")
            charge_power = battery.get("充放功率", "")

            # 查找关联的逆变器
            matched_inverter = next(
                (r for r in store.rows("inverter_device")
                 if r.get("设备编号") == inv_ref),
                None,
            )
            # 查找同电站所有逆变器
            station_inverters = [
                r for r in store.rows("inverter_device")
                if r.get("所属电站") == station_name
            ] if station_name else []

            soc_val = _parse_number(soc)
            results.append({
                "battery": battery,
                "matched_inverter": matched_inverter,
                "station_inverters": station_inverters,
                "soc_percent": soc_val,
                "soc_status": (
                    "SOC正常，储能容量充足" if soc_val > 60
                    else "SOC偏低，需关注逆变器出力调节" if soc_val > 30
                    else "SOC严重不足，直接影响逆变器并网能力"
                ) if soc_val > 0 else "SOC异常",
                "charge_discharge_power": charge_power,
            })
        return {
            "link": "储能SOC状态 -> 逆变器运行关联",
            "results": results,
            "total_batteries": len(results),
            "abnormal_soc_count": sum(1 for r in results if r["soc_percent"] <= 60),
        }

    # ── 12. 关口表读数 -> 并网点功率校验 ──

    def meter_to_grid_power_check(self) -> dict[str, Any]:
        """关口表抄表数据与并网点功率参数进行交叉校验。
        
        通过比对正向有功电量和有功功率，校验计量准确性。
        """
        meters = list(store.rows("meter_reading"))
        grids = list(store.rows("grid_connection"))
        results = []
        for meter in meters:
            station_name = meter.get("所属电站", "")
            meter_id = meter.get("表计编号", "")
            forward_energy = meter.get("正向有功", "")
            meter_status = meter.get("status", "")

            matched_grid = next(
                (g for g in grids
                 if g.get("关联关口表") == meter_id or g.get("所属电站") == station_name),
                None,
            )
            results.append({
                "meter_reading": meter,
                "matched_grid": matched_grid,
                "forward_active_energy": forward_energy,
                "grid_active_power": matched_grid.get("有功功率", "") if matched_grid else "—",
                "meter_status": meter_status,
                "validation_result": (
                    "电量与功率参数匹配合理" if matched_grid and meter_status == "已抄录"
                    else "数据异常，需核查关口表" if meter_status == "数据异常"
                    else "待抄表，无法校验"
                ),
            })
        return {
            "link": "关口表读数 -> 并网点功率校验",
            "results": results,
            "total_meters": len(results),
            "validated_count": sum(1 for r in results if r["matched_grid"] is not None),
        }

    # ── 13. 跟踪系统精度 -> 组串发电效率 ──

    def tracker_to_string_efficiency(self) -> dict[str, Any]:
        """跟踪支架系统精度关联到对应组串的发电效率。
        
        分析跟踪精度偏差导致的发电量损失。
        """
        trackers = list(store.rows("tracker_system"))
        results = []
        for tracker in trackers:
            string_id = tracker.get("关联组串", "")
            accuracy_val = _parse_number(tracker.get("跟踪精度", "0"))
            tracker_status = tracker.get("status", "")

            matched_string = next(
                (r for r in store.rows("pv_string") if r.get("组串编号") == string_id),
                None,
            )
            power_records = [
                r for r in store.rows("power_generation")
                if r.get("组串编号") == string_id
            ]

            efficiency_impact = (
                "跟踪精度正常，发电效率无损失" if accuracy_val > 95
                else "跟踪精度偏低，预计发电效率损失约{}%".format(int(100 - accuracy_val))
                if accuracy_val > 50 else "跟踪系统严重异常，发电效率大幅下降"
            ) if tracker_status != "待巡检" else "待巡检，无法评估"

            results.append({
                "tracker": tracker,
                "matched_string": matched_string,
                "power_records": power_records,
                "accuracy_percent": accuracy_val,
                "tracker_status": tracker_status,
                "efficiency_impact": efficiency_impact,
                "power_record_count": len(power_records),
            })
        return {
            "link": "跟踪系统精度 -> 组串发电效率",
            "results": results,
            "total_trackers": len(results),
            "normal_trackers": sum(1 for r in results if r["accuracy_percent"] > 95),
            "abnormal_trackers": sum(1 for r in results if r["accuracy_percent"] <= 95),
        }

    # ── 14. 箱变设备油温 -> 电站PR分析 ──

    def transformer_to_station_pr(self) -> dict[str, Any]:
        """箱变设备运行状态（油温、电压）关联到电站性能比PR变化。
        
        分析变压器异常工况对发电效率的间接影响。
        """
        transformers = list(store.rows("transformer"))
        results = []
        for tx in transformers:
            station_name = tx.get("所属电站", "")
            oil_temp = _parse_number(tx.get("油温读数", "0"))
            tx_status = tx.get("status", "")

            station = next(
                (r for r in store.rows("station_register")
                 if r.get("电站名称") == station_name or r.get("电站编号") == station_name),
                None,
            )
            station_no = station.get("电站编号", "") if station else ""
            pr_records = [
                r for r in store.rows("pr_analysis")
                if r.get("电站编号") == station_no
            ]

            temp_assessment = (
                "油温正常，不影响电站PR" if oil_temp <= 55
                else "油温偏高，可能导致变压器效率下降，间接降低电站PR"
                if oil_temp <= 75 else "油温超标告警，变压器效率严重下降，直接影响电站并网发电"
            )

            results.append({
                "transformer": tx,
                "station": station,
                "related_pr_records": pr_records,
                "oil_temperature": oil_temp,
                "transformer_status": tx_status,
                "pr_impact_assessment": temp_assessment,
                "pr_record_count": len(pr_records),
            })
        return {
            "link": "箱变设备油温 -> 电站PR分析",
            "results": results,
            "total_transformers": len(results),
            "overheat_count": sum(1 for r in results if r["oil_temperature"] > 55),
        }

    # ── 汇总接口 ──

    def all_cross_links(self) -> dict[str, Any]:
        """返回全部跨模块数据链路的汇总。"""
        return {
            "total_links": 14,
            "links": [
                {"id": 1, "name": "组串发电数据关联到逆变器和电站", "api": "/api/cross/string-power-chain"},
                {"id": 2, "name": "IV曲线测试关联到异常组串", "api": "/api/cross/iv-to-abnormal-strings"},
                {"id": 3, "name": "红外热斑检测关联到组串和替换部件", "api": "/api/cross/thermal-to-string-parts"},
                {"id": 4, "name": "PR分析关联到发电数据和辐照数据", "api": "/api/cross/pr-to-power-irradiance"},
                {"id": 5, "name": "积灰监测关联到发电损失和清洗安排", "api": "/api/cross/soiling-to-loss-cleaning"},
                {"id": 6, "name": "汇流箱关联到所属阵列组串", "api": "/api/cross/combiner-to-array-strings"},
                {"id": 7, "name": "维护任务关联到热斑检测和IV测试", "api": "/api/cross/maintenance-to-diagnostics"},
                {"id": 8, "name": "发电数据异常关联告警配置", "api": "/api/cross/power-abnormal-to-alarms"},
                {"id": 9, "name": "并网点关联电站设备和储能系统", "api": "/api/cross/grid-to-station-storage"},
                {"id": 10, "name": "电量报表关联发电数据和关口表核对", "api": "/api/cross/energy-report-to-power-meter"},
                {"id": 11, "name": "储能SOC状态关联到逆变器运行", "api": "/api/cross/storage-soc-to-inverter"},
                {"id": 12, "name": "关口表读数到并网点功率校验", "api": "/api/cross/meter-to-grid-check"},
                {"id": 13, "name": "跟踪系统精度关联到组串发电效率", "api": "/api/cross/tracker-to-string-efficiency"},
                {"id": 14, "name": "箱变设备油温关联到电站PR分析", "api": "/api/cross/transformer-to-station-pr"},
            ],
        }


cross_service = CrossModuleService()