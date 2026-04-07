// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract FirmwareRegistry {
    struct Firmware {
        string name;
        string ipfsHash;
        uint256 timestamp;
    }

    mapping(string => Firmware) public artifacts;

    function registerFirmware(string memory _name, string memory _hash) public {
        artifacts[_hash] = Firmware(_name, _hash, block.timestamp);
    }

    function isAuthentic(string memory _hash) public view returns (bool) {
        return bytes(artifacts[_hash].ipfsHash).length > 0;
    }
}