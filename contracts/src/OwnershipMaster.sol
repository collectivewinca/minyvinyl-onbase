// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {ERC721} from "openzeppelin-contracts/contracts/token/ERC721/ERC721.sol";
import {Ownable} from "openzeppelin-contracts/contracts/access/Ownable.sol";

contract OwnershipMaster is ERC721, Ownable {
    uint256 public tokenCounter;

    constructor() ERC721("Miny Ownership Master", "MINY-MASTER") Ownable(msg.sender) {}

    function mint(address to) external onlyOwner returns (uint256) {
        tokenCounter += 1;
        _safeMint(to, tokenCounter);
        return tokenCounter;
    }
}
