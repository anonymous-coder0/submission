import matplotlib.pyplot as plt


def experiment_gas_storage_efficiency():
    # 1. 定义实验数据：文件大小 (单位: MB)
    file_sizes = [0.1, 1, 5, 10, 20, 50, 100]

    # 2. 计算传统方案：全量数据直接上链的 Gas 消耗
    on_chain_gas = [size * 64000000 for size in file_sizes]

    # 3. 计算本方案：IPFS + zk-SNARK 验证的 Gas 消耗
    hybrid_gas = [300000 for _ in file_sizes]

    # 4. 打印数值结果到终端
    print("File Size (MB) | Full On-chain Gas | Proposed Hybrid Gas")
    print("-" * 55)
    for i in range(len(file_sizes)):
        # :17,.0f 表示：宽度17，千分位分隔，保留0位小数
        print(f"{file_sizes[i]:14} | {on_chain_gas[i]:17,.0f} | {hybrid_gas[i]:19,}")

    # 5. 绘图显示
    plt.figure(figsize=(9, 6))
    plt.plot(file_sizes, on_chain_gas, label='Traditional: Full On-chain', marker='x', color='red', linewidth=2)
    plt.plot(file_sizes, hybrid_gas, label='Proposed: Hybrid (IPFS+ZKP)', marker='o', color='green', linewidth=2)

    plt.yscale('log')
    plt.xlabel('Logistics Document Size (MB)', fontsize=12)
    plt.ylabel('Gas Consumption (Log Scale)', fontsize=12)
    plt.title('Storage Scalability: Gas Cost vs. Document Size', fontsize=14)
    plt.legend()
    plt.grid(True, which="both", ls="--", alpha=0.5)

    print("\n✅ Data generated successfully. Chart window opening...")
    plt.show()


if __name__ == "__main__":
    experiment_gas_storage_efficiency()