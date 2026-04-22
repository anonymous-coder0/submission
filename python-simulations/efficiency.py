import time
import matplotlib.pyplot as plt


def experiment_zkp_computation_efficiency():
    # 1. 定义实验变量：电路约束数量 (Constraints/Complexity)
    # 模拟从简单合规检查到复杂多单证逻辑的复杂度
    constraints = [1000, 5000, 10000, 20000, 50000, 100000]

    proving_times = []
    verification_times = []

    # 2. 执行性能模拟
    print(f"{'Constraints':<12} | {'Proving Time (s)':<18} | {'Verification Time (s)':<22}")
    print("-" * 60)

    for c in constraints:
        # 模拟证明生成 (Prover 端的计算开销随复杂度线性增长)
        p_start = time.time()
        # 模拟真实的 ZoKrates/SnarkJS 计算耗时 (系数 0.00003 是常见模拟值)
        time.sleep(c * 0.00003 + 0.1)
        p_time = time.time() - p_start
        proving_times.append(p_time)

        # 模拟链上验证 (Verifier 端执行效率极高，接近常数时间)
        v_start = time.time()
        time.sleep(0.04 + (c * 0.0000001))  # 模拟常数级验证耗时
        v_time = time.time() - v_start
        verification_times.append(v_time)

        print(f"{c:<12} | {p_time:<18.4f} | {v_time:<22.4f}")

    # 3. 绘制双轴对比图 (因为两个数据量级差异较大)
    fig, ax1 = plt.subplots(figsize=(10, 6))

    color = 'tab:red'
    ax1.set_xlabel('Circuit Constraints (Complexity)', fontsize=12)
    ax1.set_ylabel('Proving Time (Seconds)', color=color, fontsize=12)
    ax1.plot(constraints, proving_times, color=color, marker='o', label='Proving Time (Off-chain)')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.grid(True, ls='--', alpha=0.3)

    ax2 = ax1.twinx()  # 共享 X 轴
    color = 'tab:blue'
    ax2.set_ylabel('Verification Time (Seconds)', color=color, fontsize=12)
    ax2.plot(constraints, verification_times, color=color, marker='s', label='Verification Time (On-chain)')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.set_ylim(0, 0.2)  # 突出显示验证时间的平稳性

    plt.title('Computational Efficiency: Proving vs. Verification Cost', fontsize=14)
    fig.tight_layout()

    print("\n✅ Computational efficiency data generated. Chart opening...")
    plt.show()


# --- 执行入口 ---
if __name__ == "__main__":
    experiment_zkp_computation_efficiency()