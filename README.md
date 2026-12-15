# DeepOpen · DeepHand 灵巧手

DeepHand 提供四指直驱和五指腱驱两种硬件方案。请按铭牌选择对应的装配、供电与标定流程。

## 选择 DeepHand 型号

| 版本 | 电机与通信 | 资料入口 |
|---|---|---|
| 四指直驱 | 13 × XM335-T323-T，ID 0–12，4 Mbps | [图册、视频、物料与打印](docs/four/README.md) · [控制库](deephand_api/README.md) |
| 五指腱驱 | 15 × XL330-M288-T，ID 1–15，1 Mbps | [图册、视频、物料与打印](docs/five/README.md) · [只读检测](docs/five/examples/check_bus.py) |

**五指只接 5 V。切勿将四指配套的 12 V 电源或四指 homing 命令用于五指版。**

克隆或下载完整仓库，解压后用浏览器打开 [docs/index.html](docs/index.html)。GitHub 文件预览显示源码，在线查阅请使用上表的 Markdown 入口。


## 四指直驱版

[采购表](docs/four/files/DeepHand-Four-BOM.csv) · [打印工程](docs/four/files/DeepHand-Four-Print.zip) · [装配图与视频](docs/four/README.md) · [掌部通信板](communication_board/readme.md)

四个指组共 13 路驱动。拇指使用 0–3 号电机，食指、中指和无名指依次使用 4–6、7–9、10–12。普通指的末节随连杆被动运动。

**触觉分布**（来自 `deephand_api` 硬件布局表）：

| 手指 | 传感器型号 | 触觉单元数 | 板卡设备地址 |
|---|---|---|---|
| 拇指 | PX6AX-GEN3-DP-M2826-Omega | 127 | 1 |
| 食指 | PX6AX-GEN3-DP-S2015-Elite | 52 | 2 |
| 中指 | PX6AX-GEN3-DP-S2015-Elite | 52 | 3 |
| 无名指 | PX6AX-GEN3-DP-S2015-Elite | 52 | 4 |


### 通信检查

在仓库根目录执行以下命令。示例使用 Ubuntu，替换为实际端口。检查前退出 Wizard，确认电机独立供电、手架固定、活动范围内无人手和障碍物。

~~~bash
cd deephand_api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python examples/smoke_test.py --port /dev/ttyUSB0 --baudrate 4000000
~~~

确认 13 个 ID 全部应答、型号正确且无硬件告警，再按[首次标定步骤](docs/four/README.md)操作。归零会驱动电机寻找端点。不要将该程序用于五指版。

### 四指软件模块

|模块|功能|
|---|---|
|[控制与触觉](deephand_api/README.md)|串口配置、归零、状态读取和触觉采集|
|[触觉调试](deephand_api/docs/paxini_notes.md)|指尖传感器连接与数据检查|
|[仿真](deephand_mujoco/README.md)|在 MuJoCo 中验证姿态|
|[动作重定向](deephand_retargeter/README.md)|把手部关键点映射为关节目标|
|[摄像头遥操作](deephand_teleop/README.md)|先用打印模式核对动作，再联调仿真或硬件|

在已激活的四指环境中，从仓库根目录安装遥操作模块。首次运行可能需要下载手部识别模型，离线使用可按模块文档指定本地文件。

~~~bash
python -m pip install -e ./deephand_retargeter -e ./deephand_teleop
deephand-hand-teleop --backend print --show --debug-targets
~~~

## 五指腱驱版

[物料表](docs/five/files/DeepHand-Five-BOM.csv) · [H2D 双盘工程](docs/five/files/DeepHand-Five-Print.zip) · [结构说明](docs/five/files/DeepHand-Five-Structure.pdf) · [图文手册与演示](docs/five/README.md)

每指三路驱动，分别控制卷曲、指根屈伸和侧摆。先按手册断电检查回弹与腱线走向，再核对 5 V 电源、极性和 TTL 三针接线。

从仓库根目录进入五指示例目录。请单独使用五指 Python 环境，替换实际端口。

~~~bash
cd docs/five/examples
python -m pip install numpy pyserial dynamixel-sdk
python check_bus.py COM5
~~~

[只读脚本](docs/five/examples/check_bus.py)只查询通信状态。[轨迹示例](docs/five/examples/plan.py)只计算动作，不下发指令。更换腱线、重新张紧或拆装电机后，请重新记录行程边界。

## 使用资料

演示用于说明动作和结构，不能替代本机性能测试。各软件模块和设计文件的版权及使用条款见随附的 LICENSE。
