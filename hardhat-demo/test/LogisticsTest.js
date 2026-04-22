const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("跨境物流安全管理系统 - 论文实验验证", function () {
  let logistics;
  let owner;
  let otherAccount;

  // 在每个测试用例运行前，重新部署合约，确保环境纯净
  beforeEach(async function () {
    // 获取账户：owner 是合约部署者（模拟监管方），otherAccount 模拟非法操作者
    [owner, otherAccount] = await ethers.getSigners();

    // 部署合约
    const Logistics = await ethers.getContractFactory("LogisticsTrace");
    logistics = await Logistics.deploy();
  });

  describe("1. 核心功能测试：状态更新与混合存储", function () {
    it("应该允许所有者更新物流状态并存储 IPFS 哈希", async function () {
      const shipmentId = "SHIP-2026-UIBE-001";
      const status = 2; // 对应枚举中的 CustomsCleared (海关已清关)
      const ipfsHash = "QmXoypizjW3WknFiJnKLwHCnL72vedxjQkDDP1mXWo6uco"; // 模拟 IPFS CID
      const zkVerified = true; // 模拟 ZK-SNARKs 验证通过

      // 执行交易
      const tx = await logistics.updateLogistics(shipmentId, status, ipfsHash, zkVerified);
      const receipt = await tx.wait();

      // 输出实验数据（可直接用于论文图表）
      console.log("\n--------------------------------------------------");
      console.log(" [实验 1: 正常业务流程]");
      console.log(` 货物 ID: ${shipmentId}`);
      console.log(` 业务操作: 海关清关 (Status Code: ${status})`);
      console.log(` 交易哈希: ${receipt.hash}`);
      console.log(` 消耗 Gas: ${receipt.gasUsed.toString()}`);
      console.log("--------------------------------------------------");

      // 验证链上数据是否一致
      const shipment = await logistics.shipments(shipmentId);
      expect(shipment.id).to.equal(shipmentId);
      expect(shipment.status).to.equal(status);
      expect(shipment.ipfsHash).to.equal(ipfsHash);
      expect(shipment.zkVerified).to.equal(true);
    });
  });

  describe("2. 安全性测试：权限控制验证", function () {
    it("应该拦截非所有者的非法篡改请求", async function () {
      const shipmentId = "HACK-001";
      
      // 使用 otherAccount 尝试调用 updateLogistics
      await expect(
        logistics.connect(otherAccount).updateLogistics(
          shipmentId, 
          1, 
          "fake-hash", 
          false
        )
      ).to.be.revertedWith("Only owner can perform this action");

      console.log("\n--------------------------------------------------");
      console.log(" [实验 2: 安全性验证]");
      console.log(" 结果: ✅ 成功拦截非法账户的篡改尝试");
      console.log("--------------------------------------------------");
    });
  });

  describe("3. 数据追溯测试：查询功能", function () {
    it("应该能够正确读取历史存证信息", async function () {
      const shipmentId = "QUERY-TEST-001";
      await logistics.updateLogistics(shipmentId, 0, "hash-123", true);

      // 调用合约的 getShipment 函数（或者直接访问 mapping）
      const res = await logistics.shipments(shipmentId);
      
      expect(res.id).to.equal(shipmentId);
      console.log("\n--------------------------------------------------");
      console.log(" [实验 3: 数据追溯验证]");
      console.log(` 货物 ${shipmentId} 的隐私验证状态: ${res.zkVerified ? "已通过" : "待验证"}`);
      console.log("--------------------------------------------------");
    });
  });
});