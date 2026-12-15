# DeepOpen DeepHand · 四指直驱版

[返回型号选择](../../README.md) · [本地 HTML 手册](index.html) · [物料清单](files/DeepHand-Four-BOM.csv) · [打印包](files/DeepHand-Four-Print.zip)

13 台 XM335，ID 0–12，4 Mbps。请按四指电机铭牌核对供电。

[控制与标定](../../deephand_api/README.md) · [通信板](../../communication_board/readme.md) · [仿真](../../deephand_mujoco/README.md)

## 演示视频

- [整手机构测试](videos/DeepHand-hardware-test.mp4)
- [指尖触觉反馈](videos/DeepHand-tactile-demo.mp4)
- [手内工具操作](videos/DeepHand-inhand-tool-manip.mp4)
- [视觉遥操作](videos/DeepHand-vision-hardware-retargeting.mp4)
- [仿真与实物同步](videos/DeepHand-sim-sync-hardware-10s.mp4)

## 装配图册

### 编号、紧固件与舵盘

断电连接线束。逐台扫描 Protocol 2.0，按设备当前速率连接，设置唯一 ID 和 4 Mbps 后回读。核实编码器 180° 中位及舵盘方向，再固定舵盘。拔线先按锁扣。

[图 1](images/001.png) · [图 2](images/002.png) · [图 3](images/003.png) · [图 4](images/004.png) · [图 5](images/005.png) · [图 6](images/006.png)

### 食指、中指与无名指

食指先装 5、6 号指根电机，再接 4 号电机。为活动处留线，装 DIP 连杆、销和轴承，手动检查弯伸。中指用 7–9，无名指用 10–12。重复装配时按位置核对走线方向。

[图 7](images/007.png) · [图 8](images/008.png) · [图 9](images/009.png) · [图 10](images/010.png) · [图 11](images/011.png) · [图 12](images/012.jpg) · [图 13](images/013.png) · [图 14](images/014.png) · [图 15](images/015.png) · [图 16](images/016.png) · [图 17](images/017.png) · [图 18](images/018.png) · [图 19](images/019.png) · [图 20](images/020.png) · [图 21](images/021.png) · [图 22](images/022.png) · [图 23](images/023.png) · [图 24](images/024.png) · [图 25](images/025.png) · [图 26](images/026.png) · [图 27](images/027.png) · [图 28](images/028.png) · [图 29](images/029.png) · [图 30](images/030.png)

### 拇指模块

拇指使用 0–3 号电机，按图确认侧装方向、舵盘中位和支承位置。先试合掌部，确保拇指可与食指对指。

[图 31](images/031.png) · [图 32](images/032.png) · [图 33](images/033.png) · [图 34](images/034.png) · [图 35](images/035.png) · [图 36](images/036.png) · [图 37](images/037.png) · [图 38](images/038.png) · [图 39](images/039.png) · [图 40](images/040.png) · [图 41](images/041.png)

### 指尖传感器

普通指用 S2015-Elite，拇指用 M2826-Omega。关电后安装 DF53 线，将触觉线接到触觉通信板，逐指检查弯曲时线缆不受拉。

[图 42](images/042.png) · [图 43](images/043.png) · [图 44](images/044.png) · [图 45](images/045.png) · [图 46](images/046.png) · [图 47](images/047.png) · [图 48](images/048.png) · [图 49](images/049.png) · [图 50](images/050.png) · [图 51](images/051.png) · [图 52](images/052.png)

### 掌部与通信板

合掌前先试排四个模块，分开触觉与舵机线束。核对掌板接线图、插头方向与走线余量，再固定板卡和掌盖。合盖后逐指复查机械干涉。

[图 53](images/053.png) · [图 54](images/054.png) · [图 55](images/055.png) · [图 56](images/056.png) · [图 57](images/057.png) · [图 58](images/058.png) · [图 59](images/059.png) · [图 60](images/060.png) · [图 61](images/061.png) · [图 62](images/062.png) · [图 63](images/063.png) · [图 64](images/064.png) · [图 65](images/065.png) · [图 66](images/066.png) · [图 67](images/067.png) · [图 68](images/068.png) · [图 69](images/069.png) · [图 70](images/070.png)

## 完整手册

演示用于理解操作方式。具体表现取决于装配、标定和传感器配置。

01　/　准备

## 采购与打印

[物料与打印件清单](files/DeepHand-Four-BOM.csv)　[下载六份 3MF 工程](files/DeepHand-Four-Print.zip)　[通信板原理图](../../communication_board/Communication_Schematic.pdf)　[板卡装配图](../../communication_board/Assembly_Top.PDF)　[制板文件](../../communication_board/Gearber_Drill.zip)　

先核对 13 台 XM335-T323-T、U2D2、Power Hub、TTL 板和触觉通信板。供电按 XM335 铭牌及配套电源核对，确认极性后再接入。**严禁将四指套装的 12 V 电源用于五指版。**

解压后分别打开 Finger_Parts、Thumb_Parts、Palm_Parts_1 和 Palm_Parts_2，核对打印数量。Palm_TPU 与 TPU_Tip 使用柔性材料。安装触觉指尖前确认是否需要替代指尖，避免重复打印。保留原摆放方向，选择实际机型重新切片。先试配一组孔轴和轴承座，再印全套。

03　/　控制

## 连接与首次标定

在仓库根目录进入四指控制库。以下以 Ubuntu 为例。先退出 Wizard，确认设备端口和串口权限。固定手架，清空运动范围。

```
cd deephand_api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m deephand_api --help
python examples/smoke_test.py --port /dev/ttyUSB0 --baudrate 4000000
```

把 /dev/ttyUSB0 换成实测端口。逐一确认 ID 0–12、型号和硬件状态。少一台也要先排查，程序可能只对有响应的子集继续读数。

**下一条命令会驱动关节寻找机械端点。确认无夹线、无负载、手指活动范围无人，且能立即断电后再单独执行。**

```
python -m deephand_api --port /dev/ttyUSB0 --home
```

标定结果默认保存到 ~/.deephand/config.yaml。换机、拆装电机或零位改变后重新标定。若异常顶死或持续发热，立即断电，检查舵盘中位、ID 和连杆方向。

## 触觉与仿真

触觉板独立接入 USB。仍在控制库目录内安装图形界面依赖，按指依次轻触并核对响应。

```
python -m pip install -e ".[qt]"
python -m deephand_api.tactile.paxini_tactile_qt
```

[控制库](../../deephand_api/README.md)　[触觉调试](../../deephand_api/docs/paxini_notes.md)　[MuJoCo](../../deephand_mujoco/README.md)　[动作重定向](../../deephand_retargeter/README.md)　[摄像头遥操作](../../deephand_teleop/README.md)
