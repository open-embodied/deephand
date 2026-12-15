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
