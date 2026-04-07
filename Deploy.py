import json
from web3 import Web3
from solcx import compile_standard, install_solc

# 1. Setup & Credentials
install_solc("0.8.0")
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# USE THE NEW KEY FROM YOUR TERMINAL (Index 0)
my_address = "0xBFEABFAe329ecCAe5Cd654e2807aB3851eE59A0A"
private_key = "0xcf8496b5d147de67ec642bb375a1e482f20149b635b0fb1b4d4c02d74ec4f1e8"

# ALSO: Update your artifact CIDs here so the ledger is correct
artifacts = {
    "Tasmota32-Official": "QmSkytMDfSRa5XmxmbJGspzXTmREUWZFL2WJxn4Tist2hq",
    "Corporate-Security-Policy": "QmeTEcvi1DNzoRkgDPLLg2MmXFD2BX1mB6EabjvEeLQMac" 
}

def run_advanced_deployment():
    # Load and Compile (Same as before)
    with open("./FirmwareRegistry.sol", "r") as file:
        contract_source = file.read()

    compiled_sol = compile_standard({
        "language": "Solidity",
        "sources": {"FirmwareRegistry.sol": {"content": contract_source}},
        "settings": {"outputSelection": {"*": {"*": ["abi", "evm.bytecode"]}}},
    }, solc_version="0.8.0")

    abi = compiled_sol["contracts"]["FirmwareRegistry.sol"]["FirmwareRegistry"]["abi"]
    bytecode = compiled_sol["contracts"]["FirmwareRegistry.sol"]["FirmwareRegistry"]["evm"]["bytecode"]["object"]

    # Deploy
    print("\n--- 🛡️ EXECUTIVE-TRUST SYSTEM INITIALIZATION ---")
    nonce = w3.eth.get_transaction_count(my_address)
    tx = w3.eth.contract(abi=abi, bytecode=bytecode).constructor().build_transaction({
        "chainId": 1337, "from": my_address, "nonce": nonce, "gasPrice": w3.eth.gas_price
    })
    signed_tx = w3.eth.account.sign_transaction(tx, private_key=private_key)
    tx_receipt = w3.eth.wait_for_transaction_receipt(w3.eth.send_raw_transaction(signed_tx.raw_transaction))
    
    contract_address = tx_receipt.contractAddress
    contract = w3.eth.contract(address=contract_address, abi=abi)

    # Batch Anchor the "Truth"
    print(f"| Ledger Deployed: {contract_address}")
    print("|-------------------------------------------------------------")
    
    for name, cid in artifacts.items():
        reg_nonce = w3.eth.get_transaction_count(my_address)
        reg_tx = contract.functions.registerFirmware(name, cid).build_transaction({
            "chainId": 1337, "from": my_address, "nonce": reg_nonce, "gasPrice": w3.eth.gas_price
        })
        s_tx = w3.eth.account.sign_transaction(reg_tx, private_key=private_key)
        w3.eth.wait_for_transaction_receipt(w3.eth.send_raw_transaction(s_tx.raw_transaction))
        print(f"| ✅ ANCHORED: {name:<25} | CID: {cid[:10]}...{cid[-5:]}")

    print("|-------------------------------------------------------------")
    print("--- 💎 PROVENANCE LAYER ESTABLISHED ---\n")

    with open("contract_data.json", "w") as f:
        json.dump({"address": contract_address, "abi": abi, "artifacts": artifacts}, f)

if __name__ == "__main__":
    run_advanced_deployment()