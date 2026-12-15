# DeepOpen DeepHand · 五指腱驱版

[返回型号选择](../../README.md) · [本地 HTML 手册](index.html) · [物料清单](files/DeepHand-Five-BOM.csv) · [打印包](files/DeepHand-Five-Print.zip)

15 台 XL330-M288-T，ID 1–15，1 Mbps。只用 5 V。禁止使用仓库四指控制程序。

[整手排版 3MF](files/DeepHand-Five-Layout.3mf) · [右手 STL](files/DeepHand-Five-Right-STL.zip) · [五指结构说明](files/DeepHand-Five-Structure.pdf) · [耗材说明](files/DeepHand-Five-Filament.pdf)

在本目录运行 `python -m pip install dynamixel-sdk pyserial numpy`，将 COM5 替换为实际串口后运行 `python examples/check_bus.py COM5`。关闭 Wizard 后再运行。

[通信检查](examples/check_bus.py) · [离线轨迹计算](examples/plan.py)

## 演示视频

- [树莓抓取](videos/DeepHand-berry.mp4)
- [球体抓取](videos/DeepHand-ball.mp4)
- [高脚杯操作](videos/DeepHand-glass.mp4)
- [手势遥操作](videos/DeepHand-gestures.mp4)
- [柔顺性测试](videos/DeepHand-compliance.mp4)
- [单指联动](videos/DeepHand-finger.mp4)

## 实物图集

![五指整手与线轮实物](images/hand.jpg)
![单指弯曲测试](images/bend.jpg)
![柔性手指组件](images/modules.jpg)
![指组与掌板排布](images/palm.jpg)
![机械臂末端集成](images/wrist.jpg)

## 完整手册

## 产品概览

DeepOpen DeepHand 柔性五指灵巧手（右手）适用于机器人教学、抓取研究与控制算法开发。五根手指各有三路驱动。通过调整指根朝向与指节卷曲程度，可以从单指弯伸逐步组合出对指捏取和整手包覆动作。

### 三种动作如何配合

![关节结构示意图](images/joints.png)

- **卷曲**。一根腱线带动中、末两节联动，放线后由弹性件辅助回位。两节共享驱动，不能分别指定角度。
- **前后屈伸**。指根的一对腱线交替收放，控制手指靠近或离开掌心。
- **左右侧摆**。另一对腱线控制指间距。配合侧置拇指，可以调整指腹接触位置。

### 实验场景

| 任务 | 建议从这里开始 | 观察指标 |
| --- | --- | --- |
| 机器人教学 | 单独驱动食指，再比较三路运动 | 关节联动、回弹和线轮转向 |
| 轻物抓放 | 用拇指和食指夹取海绵，再尝试包覆软球 | 接触位置、重复成功率和滑移 |
| 控制开发 | 用 Python 记录电机状态，逐步插值两组姿态 | 跟随误差、回程差和电流变化 |

### 技术参数

| 项目 | 配置 |
| --- | --- |
| 结构 | 右手，PLA 刚性骨架与 TPU 95A HF 柔性关节，腱线传动 |
| 驱动 | 15 台 DYNAMIXEL XL330-M288-T，每指 3 路 |
| 通信 | USB 经 U2D2 转 TTL 三针，Protocol 2.0，配置速率 1 Mbps |
| 供电 | 外接 5 V 直流稳压电源，参考容量 10 A，配 Power Hub |
| 开发环境 | Windows 或 Ubuntu，Python 与 DYNAMIXEL SDK |
| 反馈 | 电机位置、速度和电流。电流不能直接换算为指尖接触力 |

工程版尚未完成整机实测。额定抓力、负载、重复精度及寿命未定。请在固定台架上进行低位、轻物实验，避免人体接触运动部件。

### 首次使用检查

已装配整机可从[接线与编号](#s4)开始。散件组装请先阅读第 2、3 节。以下为使用前检查项，实际随附配件以交付清单为准。

| 完成 | 检查项目 | 通过条件 |
| --- | --- | --- |
|  | 固定与断电 | 底座稳固，断电开关随手可及，活动范围内无人手或障碍物 |
|  | 机械状态 | 断电检查线轮、腱路和回弹，确认无缠绕和卡阻 |
|  | 供电与线束 | 电压为 5 V，极性正确，通信与电源接口无松动 |
|  | 通信 | 只读扫描能找到 ID 1 至 15，设备无告警 |
|  | 标定 | 已核对本机标定记录和起始位置，完成单轴小步测试 |

## 零件制作与整理

以下以 H2D 右手双盘工程为例，仅供自制和维护时参考。使用对应工程时，请用 Bambu Studio **打开项目**，选择 H2D 标准 0.4 mm 喷嘴、纹理 PEI 板、0.20 mm 层高。两份工程均未内嵌 G-code，需要重新切片。以下为包内说明的估算。

| 工程 | 件数 | 热床 | 用料 | 耗时 |
| --- | --- | --- | --- | --- |
| 01 · PLA 结构件 | 95 | 55 ℃ | 369.5 g | 23 小时 04 分 |
| 02 · TPU 95A HF 柔性件 | 40 | 35 ℃ | 47.4 g | 6 小时 35 分 |

合计 135 件、416.9 g、约 29 小时 39 分，不含干燥、清理和重打。单指打样请另存副本，仅保留对应零件，保留原朝向和 PLA 手绘支撑。TPU 按[耗材说明](files/DeepHand-Five-Filament.pdf)干燥，使用外置料架或匹配的直通进料路径。预览每层，检查小孔、细槽、悬空面和支撑接触处。

![PLA 零件排布](images/pla.png)![TPU 零件排布](images/tpu.png)

- PLA 分为底轮、棘轮、盖各 15 个，共 45 件。五指硬件和连接件 40 件，掌腕及电机架 5 件，另有 5 件装配辅助件。工装单独存放。
- TPU 指尖和 MCP 外皮各 5 件，46 mm 双孔内芯、内侧包覆片、外侧包覆片各 10 件。先按组件名称核数，再按指分袋。
- 按零件目录名称辨别 INDEX、MIDDLE、RING、PINKY、THUMB。中指与无名指共用一种掌连接设计，拇指有专用件。缺件时请从对应的打印工程中单独选择并补打。

## 手指装配与腱线张紧

工作台准备卡尺、匹配螺丝头的批头、镊子、尖嘴钳、斜口钳、穿线引线、记号笔、小格盒、万用表和固定底座。断电操作，剪线时戴护目镜。

**装配图解**　下方的单指结构图用于核对腱路，结合[腱线放大图](images/routing.png)和[单指动作视频](videos/DeepHand-finger.mp4)检查联动。以下是根据五指结构说明整理的建议工序，具体穿孔顺序、销位、绕向、打结和圈数需按实物试配。封盖前拍下首件两侧和线轮照片。

### 3.1　看懂一根手指

![图 4 · 单指结构与腱线走向](images/routing.png)

| 传动 | 图 4 标识 | 从手指到电机的检查方法 |
| --- | --- | --- |
| 中、末关节 PIP / DIP 联动 | A 单根弯曲腱、B 联动件、C 回弹皮筋 | 轻拉一根线，两节一起卷曲。放松后皮筋带回 |
| 指根 MCP 前后屈伸 | D 对拉线一对 | 交替牵拉，指根前后偏转，另一侧顺畅放线 |
| 指根 MCP 左右摆动 | E 对拉线一对 | 交替牵拉，指根侧摆，指尖不应明显跟着卷曲 |

每指 3 个驱动、5 条功能线段。对拉两端是否由同一根连续线形成要看实际固定方式，先别裁成 25 根等长线。拇指侧装，根部对应 CMC，远端为 MP / IP，单独确认方向。

### 3.2　机械装配检查表

1. **清件试配**。清除硬壳、滚动面、导线槽和轴承座残余支撑。透光检查通孔，用废线试穿。TPU 有层裂、缺壁或孔道粘死就重打。轴承平压入座，受力在配合圈，检查转动是否顺畅。
2. **桌面排指**。按掌端到指尖摆好 FingerEnd、FingerMid、FingerTip，左右护片按 L/R 分开。先核对两个滚动关节的接触面及 TPU 内芯孔位。用工装对齐，试插销定位，确认内外柔性片不扭转。不要强敲错位销。
3. **检查联动和回弹**。按图 4B、4C 核对连杆与皮筋固定点。手动缓慢弯伸，观察中节和末节是否连续滚动，松手看回位。若只折末节，先查联动件、销和柔性片。
4. **装指根并穿线**。将食指专用连接件与指根配合，检查两个方向都能摆动。沿图 4A、D、E 逐组走线，利用光滑金属销导向，避开螺纹和壳边。每穿一组立即手拉验证，线尾分别标“卷、屈、伸、左、右”。先留余量，外皮和指尖套最后检查有无夹线。
5. **预配电机架**。先按第 4 节逐台写 ID，再断电固定。五面电机架每面服务一指。按电机架分层，上层卷指、中层前后、下层侧摆。按实际姿态和试拉结果核对，保留插头和棘轮操作空间。
6. **合掌前理线**。先摆放五个指组，检查拇指对掌方向。让每指线束进入对应电机面，电线与活动腱分开。合拢 PalmTOP / PalmBOT 前逐根抽拉，用照片记录路径。若锁紧后摩擦变大，重新开掌查夹线。
7. **装线轮并张紧**。核对 BaseSpool、Ratchet、SpoolCover 配合及舵盘固定。手指放在自然位，电机保留双向余量。对拉组要做到收一边时另一边释放。先消除明显松弛，再小步调棘轮，每次调完走完整个可用行程。若松手仍偏向一侧，先平衡两侧张力。
8. **复制与复检**。首指连续手动弯伸 10 次无脱槽、卡滞或明显迟滞后，再复制其余各指。装好防护盖再复查。保留可重张紧的线尾，确认不会卷入相邻轮后再修剪。

## 接线和写入 ID

接线前请核对下列参数，并查看[扫描界面](images/scan.png)和[参数界面](images/wizard.png)。

```
电脑 ─ USB 数据线 ─ U2D2 ─ TTL 三针 ─ Power Hub ─ TTL 支路 ─ XL330
                                        ↑
                       单路 5 V 稳压电源，经可快速断电的开关
```

XL330 推荐 5 V，工作范围 3.7–6.0 V。Hub 额定最大 10 A，不能把高电压降为 5 V。单台在 5 V 堵转时约 1.47 A，15 台同时堵转理论合计约 22 A，远超该供电路径。**禁止用整手堵转试力**。出现压降、重启或持续发热立即断电。不要靠提高电压或单换更大电源解决。核对各支路线材及插头承载能力。

1. 固定手架，先不带腱负载。断电核对 GND、VDD、DATA，确认 Hub 只接一路输入。用表测空载电压和极性，断电后再接第一台。每次改线先断外部电源。
2. Wizard 选实际端口、Protocol 2.0。新机优先扫 57,600 bps、ID 1，找不到再扩大扫描。保持 Torque OFF，每次只接一台新机，写入唯一 ID，设置 1,000,000 bps，按新速率回读，再贴标签。
3. 按下表接入。每根手指对应一组连续的驱动编号。每轴还需人工核对运动方向，不根据正负号猜测开合。

![ROBOTIS · 扫描设备](images/scan.png)![ROBOTIS · 设备参数](images/wizard.png)

| 指组 | 卷曲 | 指根前后 | 指根侧摆 |
| --- | --- | --- | --- |
| 无名指 | 1 | 2 | 3 |
| 食指 | 4 | 5 | 6 |
| 拇指 | 7 | 8 | 9 |
| 中指 | 10 | 11 | 12 |
| 小指 | 13 | 14 | 15 |

4. 先扫单指，再整手复扫，确保 1–15 各出现一次、无硬件告警。扭矩关闭时逐轴轻动，核对当前位置变化。记录 ID、手指、正方向、自然位、两端位置及线尾照片。退出 Wizard 释放串口。

## Python 控制和标定

使用 Python 和 DYNAMIXEL SDK 连接 DeepOpen 灵巧手。新建工作目录并在其中打开终端，按操作系统选择一组命令。

**Windows PowerShell**

```
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy dynamixel-sdk pyserial
.\.venv\Scripts\python.exe -m serial.tools.list_ports -v
```

**Ubuntu**

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy dynamixel-sdk pyserial
ls -l /dev/serial/by-id/
```

若 Ubuntu 串口属 dialout 且当前用户无权限，执行 sudo usermod -aG dialout "$USER" 后重新登录，再激活虚拟环境。下文 Windows 的 python 请替换为 .\.venv\Scripts\python.exe。

### 5.1　先只读，再标定

将下面内容保存为当前工作目录下的 check_bus.py。运行 python check_bus.py COM5 或 python check_bus.py /dev/serial/by-id/实际设备名。此脚本只做通信查询。单指阶段将 range(1, 16) 换成 (4, 5, 6)。

```
import sys
from dynamixel_sdk import PortHandler, PacketHandler, COMM_SUCCESS

port = PortHandler(sys.argv[1])
sdk = PacketHandler(2.0)
if not port.openPort():
    raise SystemExit("无法打开串口")
try:
    if not port.setBaudRate(1000000):
        raise SystemExit("波特率设置失败")
    for mid in range(1, 16):
        model, result, error = sdk.ping(port, mid)
        if result != COMM_SUCCESS or error:
            print(mid, "异常", sdk.getTxRxResult(result), sdk.getRxPacketError(error))
        else:
            print(mid, "在线，型号编号", model)
finally:
    port.closePort()
```

### 5.2　逐轴标定与试动

1. 确认 15 个 ID 均在线。关闭 Python 串口连接，打开 DYNAMIXEL Wizard，保持扭矩关闭，检查每轴的当前位置和工作模式。
2. 将手指置于自然位，按第 4 节的编号逐轴记录自然位置。缓慢活动对应关节，在无卡滞范围内往返两次，记录每轴的最小值、最大值和正向动作。遇到数值跨零跳变、行程不变或相邻手指被牵动时，先检查线轮和腱路。
3. 按 ID 1 至 15 的顺序将实测数据保存到本机 JSON 文件中。用 current 记录 15 个当前位置，用 limits 记录 15 对从小到大的行程边界。所有输入须使用同一位置单位，换线或重新张紧后请重新标定。
4. 首次通电试动时，在 Wizard 中仅选择一个轴。扭矩关闭时确认工作模式和限流、限速设置，目标位置设为当前位置。确认手指周围无人或障碍后，仅使能该轴，小步移动并观察反馈。试动完成后关闭扭矩。若有持续过流、卡滞或异常发热，立即切断外部电源。

### 5.3　用 Python 规划单轴动作

以下示例只计算轨迹，不连接设备。以食指卷曲轴 ID 4 为例，每次移动全行程的 2%，两端各预留 10%。返回 11 帧目标位置，单位与输入一致。

```
import numpy as np

def plan_step(current, limits, motor_id=4, direction=1):
    q = np.asarray(current, dtype=float)
    bounds = np.asarray(limits, dtype=float)
    if q.shape != (15,) or bounds.shape != (15, 2):
        raise ValueError("检查轴数")
    if motor_id not in range(1, 16) or direction not in (-1, 1):
        raise ValueError("检查 ID 和方向")
    lo, hi = bounds.T
    if not np.isfinite(bounds).all() or not np.isfinite(q).all() or np.any(hi <= lo):
        raise ValueError("无效标定")
    start = (q - lo) / (hi - lo)
    if np.any((start < 0.1) | (start > 0.9)):
        raise ValueError("先人工核实各轴距端点的余量")
    goal = start.copy()
    goal[motor_id - 1] += direction * 0.02
    if np.any((goal < 0.1) | (goal > 0.9)):
        raise ValueError("目标超出试动区间")
    return lo + np.linspace(start, goal, 11) * (hi - lo)
```

将代码保存为 plan.py。调用 plan_step(current, limits, motor_id=4, direction=1)，检查输出的第 4 列是否符合预期，其余 14 列应保持原值。反向运动可指定 direction=-1。

联机控制时，先退出 Wizard，确认实际工作模式、位置单位、速度限制和扭矩状态。逐帧写入目标位置前应回读当前状态，核对实际位置与上一帧目标。通信中断、跟随误差持续增大或腱线脱槽时停止动作并断电。完成单轴测试后再组合多指姿态。

## 验收和故障排查

| 阶段 | 建议通过条件 | 失败时先查 |
| --- | --- | --- |
| 单指断电 | 连续 10 次卷曲回弹，侧摆无刮擦 | 护片方向、滚动面、皮筋、导销和夹线 |
| 整手通信 | 重启两次，15 轴全部在线 | 新机重号、波特率、端口占用、支路压降 |
| 单轴带电 | 每轴小步往返，动作与记录一致 | ID 对应关系、线轮绕向、预紧和标定 |
| 整手空载 | 慢速张合 20 次无掉线、跳齿或异常温升 | 分组动作排查供电、磨线及过紧关节 |
| 轻物抓放 | 桌面低位用海绵块捏放 10 次，记录成功数和滑落位置 | 先看拇指对位、指腹接触和回差，再调整控制参数 |

**维护记录模板**。每次换线、重张紧、拆轮或换舵机后重做相关检查并重新标定整手。保留原始配置便于比较。

| 日期 / 版本 | 指组 / ID | 销和线规格 | 正向动作 | 最小 / 自然 / 最大 rad | 空载电流和温度 | 循环次数 / 故障 | 照片与 JSON |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 待填 |  |  |  |  |  |  |  |
