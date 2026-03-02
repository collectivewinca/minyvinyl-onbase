// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {Script} from "forge-std/Script.sol";
import {OwnershipMaster} from "src/OwnershipMaster.sol";
import {MixtapeEditions} from "src/MixtapeEditions.sol";

contract DeployScript is Script {
    function run() external {
        vm.startBroadcast();
        new OwnershipMaster();
        new MixtapeEditions("https://api.minyvinyl.com/mixtapes/{id}.json");
        vm.stopBroadcast();
    }
}
