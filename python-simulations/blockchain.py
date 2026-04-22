import time
import threading
import numpy as np
import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor


class PerformanceEvaluator:
    def __init__(self):
        self.latencies = []
        self.tps_history = []
        self.lock = threading.Lock()

    def simulate_transaction(self, tx_id):
        """模拟完整的 On-chain/Off-chain 协同流程"""
        start = time.time()
        try:
            # 模拟 IPFS 上传延迟 (20-50ms)
            time.sleep(np.random.uniform(0.02, 0.05))
            # 模拟本地 ZKP 证明生成延迟 (100-300ms)
            time.sleep(np.random.uniform(0.1, 0.3))
            # 模拟链上验证与共识延迟 (50-150ms)
            time.sleep(np.random.uniform(0.05, 0.15))

            duration = time.time() - start
            with self.lock:
                self.latencies.append(duration)
            return True
        except:
            return False

    def run_stress_test(self, total_tx=200, concurrent_users=10):
        print(f"Starting Stability Test: {total_tx} txs...")
        start_time = time.time()

        with ThreadPoolExecutor(max_workers=concurrent_users) as executor:
            for i in range(0, total_tx, 20):
                batch_start = time.time()
                futures = [executor.submit(self.simulate_transaction, j) for j in range(i, i + 20)]
                [f.result() for f in futures]

                # 记录瞬时 TPS
                elapsed = time.time() - batch_start
                self.tps_history.append(20 / elapsed)

        self.plot_results()

    def plot_results(self):
        plt.figure(figsize=(8, 4))
        plt.plot(self.tps_history, marker='s', color='black', label='Throughput (TPS)')
        plt.axhline(y=np.mean(self.tps_history), color='r', linestyle='--', label='Mean TPS')
        plt.title("System Throughput Stability (Algorithm 1 & 2)")
        plt.xlabel("Test Batch (20 tx/batch)")
        plt.ylabel("Transactions Per Second")
        plt.legend()
        plt.grid(True, linestyle=':')
        plt.show()


if __name__ == "__main__":
    evaluator = PerformanceEvaluator()
    evaluator.run_stress_test()