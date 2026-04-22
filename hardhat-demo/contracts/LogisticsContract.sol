// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract LogisticsTrace {
    address public owner;

    enum ShipmentStatus {
        Created,
        InTransit,
        CustomsCleared,
        Delivered
    }

    struct Shipment {
        string id;
        ShipmentStatus status;
        string ipfsHash; // 新增：指向 IPFS 上的原始单据 (PDF/Image)
        bool zkVerified; // 新增：隐私合规性验证标志
        uint256 lastUpdateTime;
        address updatedBy;
    }

    mapping(string => Shipment) public shipments;

    event ShipmentUpdated(
        string indexed id,
        ShipmentStatus status,
        string ipfsHash
    );

    constructor() {
        owner = msg.sender;
    }

    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner can perform this action");
        _;
    }

    // 整合后的更新函数：同时处理状态、IPFS和模拟ZK结果
    function updateLogistics(
        string memory _id,
        uint8 _status,
        string memory _ipfsHash,
        bool _zkVerified
    ) public onlyOwner {
        shipments[_id] = Shipment({
            id: _id,
            status: ShipmentStatus(_status),
            ipfsHash: _ipfsHash,
            zkVerified: _zkVerified,
            lastUpdateTime: block.timestamp,
            updatedBy: msg.sender
        });

        emit ShipmentUpdated(_id, ShipmentStatus(_status), _ipfsHash);
    }
}