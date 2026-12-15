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
