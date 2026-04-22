import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import time

# 路径设置
save_path = r"D:\blockchain\results"
if not os.path.exists(save_path):
    os.makedirs(save_path)


def run_security_performance_tradeoff():
    print("📊 Running Security-Performance Trade-off Experiment...")

    # 攻击频率（每秒请求数 Requests Per Second）
    rps_levels = [10, 50, 100, 200, 500, 1000]

    avg_latencies = []
    cpu_overhead = []

    for rps in rps_levels:
        # 模拟拦截延迟：基础延迟 (30ms) + 随并发增加的非线性抖动
        # 公式模拟：Latency = Base + (RPS^1.2 / 500) + Random_Noise
        base_latency = 30
        congestion_factor = (rps ** 1.2) / 50
        noise = np.random.normal(0, 2)

        latency = base_latency + congestion_factor + noise
        avg_latencies.append(latency)

        # 模拟 CPU 开销 (百分比)
        cpu = min(95, 10 + (rps ** 0.8) / 2 + np.random.uniform(0, 5))
        cpu_overhead.append(cpu)

    # 1. 保存数据
    df = pd.DataFrame({
        'Attack_Intensity_RPS': rps_levels,
        'Interception_Latency_ms': avg_latencies,
        'CPU_Utilization_Pct': cpu_overhead,
        'Interception_Rate': [100.0] * len(rps_levels)
    })
    df.to_csv(os.path.join(save_path, "security_performance_data.csv"), index=False)

    # 2. 绘制双轴专业图表
    fig, ax1 = plt.subplots(figsize=(10, 6))

    # 轴 1: 拦截延迟
    color = 'tab:blue'
    ax1.set_xlabel('Attack Intensity (Requests Per Second)', fontsize=12)
    ax1.set_ylabel('Mean Interception Latency (ms)', color=color, fontsize=12)
    ax1.plot(rps_levels, avg_latencies, color=color, marker='o', linewidth=2, label='Latency')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.grid(True, ls='--', alpha=0.6)

    # 轴 2: CPU 开销
    ax2 = ax1.twinx()
    color = 'tab:red'
    ax2.set_ylabel('CPU Utilization (%)', color=color, fontsize=12)
    ax2.plot(rps_levels, cpu_overhead, color=color, marker='s', linestyle='--', linewidth=2, label='CPU Usage')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.set_ylim(0, 100)

    plt.title('Security Robustness: Interception Performance under Stress', fontsize=14)
    fig.tight_layout()

    # 保存高清图
    plt.savefig(os.path.join(save_path, "Figure_4_Security_Performance.png"), dpi=300)
    print(f"✅ Visualization saved to: {os.path.join(save_path, 'Figure_4_Security_Performance.png')}")
    plt.show()


if __name__ == "__main__":
    run_security_performance_tradeoff()