# 光伏电站智能运维管理系统

光伏工程师、运维技师和数据分析师共同管理光伏电站设备，监测发电数据，诊断组串故障后按运维规程生成维护任务。

界面使用 Vue 3 + Vite + TypeScript，服务使用 FastAPI（Python）。
两边各自独立启动，前端 dev server 已关掉自动打开页面，启动后按终端打印的地址手工打开。

## 目录结构

```text
.
├── frontend/                 Vue 3 + Vite + TypeScript 前端
│   ├── src/views/WorkbenchView.vue|tsx  全部模块共享工作台
│   ├── src/data/modules.ts              18个业务模块配置
│   ├── src/api/              统一请求封装
│   └── vite.config.ts        dev server 配置（open: false）
├── backend/                  FastAPI（Python） 后端
│   ├── app/routers/resource.py  通用查询/导出/登记/动作接口
│   ├── app/services/<key>.py    每个模块独立领域逻辑
│   ├── app/services/base.py     共享服务骨架
│   └── app/store.py          内存数据仓库与示例数据
├── .gitignore
└── docker-compose.yml
```

## 启动

### 后端

```bash
cd backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
./run.sh
```

健康检查：`curl http://127.0.0.1:8000/api/health`

### 前端

```bash
cd frontend
npm ci
npm run dev
```

前端默认监听 `http://127.0.0.1:5173/`，dev server 不会自动打开浏览器，
需要自己访问。`/api` 由 vite 代理到后端 `http://127.0.0.1:8000`。

## 业务模块

| 模块 | 目录 | 业务对象 | 主要字段 |
| --- | --- | --- | --- |
| 电站档案 | `station_register` | 电站档案 | 电站编号、电站名称、装机容量 |
| 逆变器管理 | `inverter_device` | 逆变器档案 | 设备编号、所属电站、额定功率 |
| 组串管理 | `pv_string` | 组串档案 | 组串编号、所属阵列、组件数量 |
| 发电数据 | `power_generation` | 发电记录 | 记录编号、组串编号、发电功率 |
| 辐照数据 | `irradiance_data` | 辐照记录 | 记录编号、电站编号、水平辐照 |
| 汇流箱 | `combiner_box` | 汇流箱档案 | 设备编号、所属阵列、输入路数 |
| 箱变设备 | `transformer` | 箱变档案 | 设备编号、所属电站、额定容量 |
| IV曲线测试 | `iv_curve_test` | 测试记录 | 测试编号、组串编号、开路电压 |
| 红外热斑 | `thermal_image` | 热斑记录 | 记录编号、组串编号、热斑温度 |
| 积灰监测 | `soiling_monitor` | 积灰记录 | 记录编号、组串编号、积灰程度 |
| 维护任务 | `maintenance_task` | 任务记录 | 任务编号、对应设备、故障描述 |
| 替换部件 | `replacement_part` | 部件档案 | 部件编号、部件名称、适用设备 |
| 并网点 | `grid_connection` | 并网记录 | 并网点编号、所属电站、接入电压 |
| PR分析 | `pr_analysis` | PR记录 | 记录编号、电站编号、理论发电量 |
| 告警配置 | `alarm_config` | 告警规则 | 规则编号、监测指标、告警阈值 |
| 跟踪系统 | `tracker_system` | 跟踪记录 | 记录编号、跟踪器编号、当前倾角 |
| 关口表 | `meter_reading` | 表计记录 | 表计编号、所属电站、正向有功 |
| 接地检测 | `ground_resistance` | 接地记录 | 记录编号、电站编号、接地电阻 |
| 电量报表 | `energy_report` | 报表记录 | 报表编号、电站编号、统计周期 |
| 储能系统 | `battery_storage` | 储能记录 | 记录编号、储能编号、额定容量 |

## 约定

- 全部模块共享`frontend/src/views/WorkbenchView.vue|tsx`和一套资源路由。
- 各模块的校验和状态流转位于对应的服务文件中。
- 列表接口统一返回 `{ items, total, page, size }`，动作接口统一返回 `{ ok, message }`。
- 状态流转只允许在 `app/services` 里改，路由层不做业务判断。
