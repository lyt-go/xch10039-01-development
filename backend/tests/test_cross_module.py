"""跨模块业务逻辑测试：验证14组数据链路的正确性和完整性。"""

import os
import sys
import unittest

# Ensure backend is on path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.services.cross_module import CrossModuleService, cross_service


class TestCrossModuleLinks(unittest.TestCase):
    """验证14组跨模块数据链路。"""

    def test_01_string_power_chain(self):
        """组串发电数据关联到逆变器和电站。"""
        r = cross_service.string_power_chain("PV_S-0002")
        self.assertIn("link", r)
        self.assertGreaterEqual(r["summary"]["string_count"], 1)
        self.assertGreaterEqual(r["summary"]["power_record_count"], 1)
        self.assertGreaterEqual(r["summary"]["station_count"], 1)
        self.assertGreaterEqual(r["summary"]["inverter_count"], 1)

    def test_01b_all_string_power_chains(self):
        """全量组串-发电-逆变器-电站链路汇总。"""
        r = cross_service.all_string_power_chains()
        self.assertIn("total_strings", r)
        self.assertGreater(r["total_strings"], 0)

    def test_02_iv_to_abnormal_strings(self):
        """IV曲线测试关联到异常组串。"""
        r = cross_service.iv_test_to_abnormal_strings()
        self.assertGreater(r["total_tests"], 0)
        self.assertIn("abnormal_test_count", r)
        self.assertGreaterEqual(r["abnormal_test_count"], 1)

    def test_03_thermal_to_string_parts(self):
        """红外热斑检测关联到组串和替换部件。"""
        r = cross_service.thermal_to_string_and_parts()
        self.assertGreater(r["total_detections"], 0)
        self.assertGreaterEqual(r["severe_count"], 1)
        for item in r["results"]:
            self.assertIn("thermal_image", item)
            self.assertIn("suggested_parts", item)

    def test_04_pr_to_power_irradiance(self):
        """PR分析关联到发电数据和辐照数据。"""
        r = cross_service.pr_analysis_to_power_and_irradiance()
        self.assertEqual(r["total_pr_records"], 3)
        for item in r["results"]:
            self.assertIn("pr_record", item)
            self.assertIn("related_irradiance_count", item)

    def test_05_soiling_to_loss_cleaning(self):
        """积灰监测关联到发电损失和清洗安排。"""
        r = cross_service.soiling_to_loss_and_cleaning()
        self.assertGreater(r["total_soiling_records"], 0)
        self.assertGreaterEqual(r["needs_cleaning_count"], 1)
        for item in r["results"]:
            self.assertIn("cleaning_tasks", item)

    def test_06_combiner_to_array_strings(self):
        """汇流箱关联到所属阵列组串。"""
        r = cross_service.combiner_to_array_strings()
        self.assertGreater(r["total_combiners"], 0)
        for item in r["results"]:
            self.assertIn("associated_strings", item)
        # CB-HB-02 is abnormal
        self.assertTrue(any(item["has_abnormal"] for item in r["results"]))

    def test_07_maintenance_to_diagnostics(self):
        """维护任务关联到热斑检测和IV测试。"""
        r = cross_service.maintenance_to_diagnostics()
        self.assertGreater(r["total_tasks"], 0)
        for item in r["results"]:
            self.assertIn("task", item)
            self.assertIn("related_iv_tests", item)

    def test_08_power_abnormal_to_alarms(self):
        """发电数据异常关联告警配置。"""
        r = cross_service.power_abnormal_to_alarms()
        self.assertGreaterEqual(r["total_abnormal"], 1)
        for item in r["results"]:
            self.assertIn("matching_alarms", item)

    def test_09_grid_to_station_storage(self):
        """并网点关联电站设备和储能系统。"""
        r = cross_service.grid_to_station_and_storage()
        self.assertGreater(r["total_grid_points"], 0)
        for item in r["results"]:
            self.assertIn("grid", item)
            self.assertIn("storage_records", item)
            self.assertIn("active_power", item)

    def test_10_energy_report_to_power_meter(self):
        """电量报表关联发电数据和关口表核对。"""
        r = cross_service.energy_report_to_power_and_meter()
        self.assertGreater(r["total_reports"], 0)
        for item in r["results"]:
            self.assertIn("report", item)
            self.assertIn("meter_readings", item)
            self.assertIn("estimated_total_power", item)
            self.assertIn("reconciliation_note", item)

    def test_11_storage_soc_to_inverter(self):
        """储能SOC状态关联到逆变器运行。"""
        r = cross_service.storage_soc_to_inverter()
        self.assertGreater(r["total_batteries"], 0)
        self.assertIn("abnormal_soc_count", r)
        for item in r["results"]:
            self.assertIn("battery", item)
            self.assertIn("soc_percent", item)
            self.assertIn("soc_status", item)
            self.assertIn("station_inverters", item)

    def test_12_meter_to_grid_power_check(self):
        """关口表读数到并网点功率校验。"""
        r = cross_service.meter_to_grid_power_check()
        self.assertGreater(r["total_meters"], 0)
        self.assertIn("validated_count", r)
        for item in r["results"]:
            self.assertIn("meter_reading", item)
            self.assertIn("forward_active_energy", item)
            self.assertIn("validation_result", item)

    def test_13_tracker_to_string_efficiency(self):
        """跟踪系统精度关联到组串发电效率。"""
        r = cross_service.tracker_to_string_efficiency()
        self.assertGreater(r["total_trackers"], 0)
        self.assertIn("abnormal_trackers", r)
        for item in r["results"]:
            self.assertIn("tracker", item)
            self.assertIn("accuracy_percent", item)
            self.assertIn("efficiency_impact", item)

    def test_14_transformer_to_station_pr(self):
        """箱变设备油温关联到电站PR分析。"""
        r = cross_service.transformer_to_station_pr()
        self.assertGreater(r["total_transformers"], 0)
        self.assertIn("overheat_count", r)
        for item in r["results"]:
            self.assertIn("transformer", item)
            self.assertIn("oil_temperature", item)
            self.assertIn("pr_impact_assessment", item)

    def test_all_cross_links(self):
        """验证跨模块链路总数和完整性。"""
        r = cross_service.all_cross_links()
        self.assertEqual(r["total_links"], 14)
        self.assertEqual(len(r["links"]), 14)
        link_names = [l["name"] for l in r["links"]]
        self.assertIn("组串发电数据关联到逆变器和电站", link_names)
        self.assertIn("IV曲线测试关联到异常组串", link_names)
        self.assertIn("红外热斑检测关联到组串和替换部件", link_names)
        self.assertIn("PR分析关联到发电数据和辐照数据", link_names)
        self.assertIn("积灰监测关联到发电损失和清洗安排", link_names)
        self.assertIn("汇流箱关联到所属阵列组串", link_names)
        self.assertIn("维护任务关联到热斑检测和IV测试", link_names)
        self.assertIn("发电数据异常关联告警配置", link_names)
        self.assertIn("并网点关联电站设备和储能系统", link_names)
        self.assertIn("电量报表关联发电数据和关口表核对", link_names)
        self.assertIn("储能SOC状态关联到逆变器运行", link_names)
        self.assertIn("关口表读数到并网点功率校验", link_names)
        self.assertIn("跟踪系统精度关联到组串发电效率", link_names)
        self.assertIn("箱变设备油温关联到电站PR分析", link_names)
        for link in r["links"]:
            self.assertTrue(link["api"].startswith("/api/cross/"))


class TestCrossModuleDataIntegrity(unittest.TestCase):
    """验证跨模块关联数据的业务完整性。"""

    def test_string_ids_match(self):
        """组串编号在发电数据、IV测试、红外热斑、积灰监测中一致。"""
        from app.store import store
        pv_ids = {r["组串编号"] for r in store.rows("pv_string")}
        power_ids = {r["组串编号"] for r in store.rows("power_generation")}
        iv_ids = {r["组串编号"] for r in store.rows("iv_curve_test")}
        thermal_ids = {r["组串编号"] for r in store.rows("thermal_image")}
        soiling_ids = {r["组串编号"] for r in store.rows("soiling_monitor")}

        for pid in power_ids:
            self.assertIn(pid, pv_ids, f"power_generation references unknown pv_string {pid}")
        for pid in iv_ids:
            self.assertIn(pid, pv_ids, f"iv_curve_test references unknown pv_string {pid}")
        for pid in thermal_ids:
            self.assertIn(pid, pv_ids, f"thermal_image references unknown pv_string {pid}")
        for pid in soiling_ids:
            self.assertIn(pid, pv_ids, f"soiling_monitor references unknown pv_string {pid}")

    def test_station_ids_match(self):
        """电站编号在辐照数据、箱变、并网点、PR分析、接地检测、关口表、电量报表中一致。"""
        from app.store import store
        station_ids = {r["电站编号"] for r in store.rows("station_register")}

        for r in store.rows("irradiance_data"):
            self.assertIn(r["电站编号"], station_ids, f"irradiance_data references unknown station {r['电站编号']}")
        for r in store.rows("pr_analysis"):
            self.assertIn(r["电站编号"], station_ids, f"pr_analysis references unknown station {r['电站编号']}")
        for r in store.rows("ground_resistance"):
            self.assertIn(r["电站编号"], station_ids, f"ground_resistance references unknown station {r['电站编号']}")
        for r in store.rows("energy_report"):
            self.assertIn(r["电站编号"], station_ids, f"energy_report references unknown station {r['电站编号']}")

    def test_abnormal_strings_have_diagnostics(self):
        """发电异常的组串都有对应的IV测试或热斑检测。"""
        from app.store import store
        abnormal_strings = [
            r["组串编号"] for r in store.rows("pv_string")
            if r.get("status") in ("发电异常", "已停运")
        ]
        iv_ids = {r["组串编号"] for r in store.rows("iv_curve_test")}
        thermal_ids = {r["组串编号"] for r in store.rows("thermal_image")}
        for sid in abnormal_strings:
            has_diagnosis = sid in iv_ids or sid in thermal_ids
            self.assertTrue(has_diagnosis, f"Abnormal string {sid} lacks diagnostic records")

    def test_needs_cleaning_soiling_has_power_data(self):
        """建议清洗的积灰记录关联到对应的发电数据。"""
        from app.store import store
        cleaning_needed = [
            r["组串编号"] for r in store.rows("soiling_monitor")
            if r.get("status") == "建议清洗"
        ]
        power_ids = {r["组串编号"] for r in store.rows("power_generation")}
        for sid in cleaning_needed:
            self.assertIn(sid, power_ids, f"String {sid} needs cleaning but has no power data")

    def test_pv_string_count_matches(self):
        """验证总记录数符合预期：电站3/组串4/逆变器4/发电4/辐照4/IV4/热斑3/积灰4/维护3/部件3/并网3/PR3..."""
        from app.store import store
        self.assertEqual(len(store.rows("station_register")), 3)
        self.assertEqual(len(store.rows("pv_string")), 4)
        self.assertEqual(len(store.rows("inverter_device")), 4)
        self.assertEqual(len(store.rows("power_generation")), 4)
        self.assertEqual(len(store.rows("irradiance_data")), 4)
        self.assertEqual(len(store.rows("iv_curve_test")), 4)
        self.assertEqual(len(store.rows("thermal_image")), 3)
        self.assertEqual(len(store.rows("soiling_monitor")), 4)
        self.assertEqual(len(store.rows("maintenance_task")), 3)
        self.assertEqual(len(store.rows("replacement_part")), 3)
        self.assertEqual(len(store.rows("grid_connection")), 3)
        self.assertEqual(len(store.rows("pr_analysis")), 3)
        self.assertEqual(len(store.rows("tracker_system")), 3)
        self.assertEqual(len(store.rows("battery_storage")), 3)
        self.assertEqual(len(store.rows("ground_resistance")), 3)

    def test_storage_has_station_association(self):
        """储能记录关联到有效的电站。"""
        from app.store import store
        station_names = {r["电站名称"] for r in store.rows("station_register")}
        for r in store.rows("battery_storage"):
            self.assertIn(r.get("所属电站", ""), station_names,
                          f"battery_storage {r['储能编号']} references unknown station")

    def test_tracker_has_string_association(self):
        """跟踪系统记录关联到有效的组串。"""
        from app.store import store
        pv_ids = {r["组串编号"] for r in store.rows("pv_string")}
        for r in store.rows("tracker_system"):
            sid = r.get("关联组串", "")
            if sid and sid != "—":
                self.assertIn(sid, pv_ids, f"tracker_system references unknown pv_string {sid}")

    def test_grid_has_meter_association(self):
        """并网点记录有关联关口表。"""
        from app.store import store
        meter_ids = {r["表计编号"] for r in store.rows("meter_reading")}
        for r in store.rows("grid_connection"):
            meter = r.get("关联关口表", "")
            if meter:
                self.assertIn(meter, meter_ids, f"grid_connection references unknown meter {meter}")


if __name__ == "__main__":
    unittest.main()