<template>
  <div class="app-shell">
    <aside class="app-side">
      <h1 class="app-title">光伏电站智能运维管理系统</h1>
      <nav class="nav-list">
        <RouterLink v-for="item in navItems" :key="item.path" :to="item.path" class="nav-item">
          {{ item.label }}
        </RouterLink>
      </nav>
    </aside>
    <main class="app-main">
      <header class="app-head">
        <span class="head-desc">光伏工程师、运维技师和数据分析师共同管理光伏电站设备，监测发电数据，诊断组串故障后按运维规程生成维护任务。</span>
      </header>
      <RouterView :key="$route.path" />
    </main>
  </div>
</template>

<script setup lang="ts">
const navItems = [{ label: "运营概览", path: "/" }, { label: "跨模块链路", path: "/cross-links" }, { label: "电站档案", path: "/station_register" }, { label: "逆变器管理", path: "/inverter_device" }, { label: "组串管理", path: "/pv_string" }, { label: "发电数据", path: "/power_generation" }, { label: "辐照数据", path: "/irradiance_data" }, { label: "汇流箱", path: "/combiner_box" }, { label: "箱变设备", path: "/transformer" }, { label: "IV曲线测试", path: "/iv_curve_test" }, { label: "红外热斑", path: "/thermal_image" }, { label: "积灰监测", path: "/soiling_monitor" }, { label: "维护任务", path: "/maintenance_task" }, { label: "替换部件", path: "/replacement_part" }, { label: "并网点", path: "/grid_connection" }, { label: "PR分析", path: "/pr_analysis" }, { label: "告警配置", path: "/alarm_config" }, { label: "跟踪系统", path: "/tracker_system" }, { label: "关口表", path: "/meter_reading" }, { label: "接地检测", path: "/ground_resistance" }, { label: "电量报表", path: "/energy_report" }, { label: "储能系统", path: "/battery_storage" }]
</script>
