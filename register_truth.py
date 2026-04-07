from web3 import Web3

# 1. Connect to Ganache
ganache_url = http127.0.0.17545
web3 = Web3(Web3.HTTPProvider(ganache_url))

# 2. Set your Corporate Account (Copy the first Address from Ganache)
corporate_address = YOUR_GANACHE_ACCOUNT_ADDRESS

# 3. Enter your Smart Contract Address (from when you deployed Provenance.sol)
contract_address = YOUR_DEPLOYED_CONTRACT_ADDRESS

# 4. The Truth from IPFS (The CID you copied in Step 1)
ipfs_cid = PASTE_YOUR_CID_HERE

print(fConnecting to Blockchain... {web3.is_connected()})
print(fRegistering Identity for {ipfs_cid})

# This simulates the Registration action in your framework
# In a full demo, you would call the contract function here