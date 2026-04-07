def check_integrity(received_file_cid):
    is_valid = contract.functions.isAuthentic(received_file_cid).call()
    if is_valid:
        print("✅ VERIFIED: This is an official corporate artifact.")
    else:
        print("❌ WARNING: Unauthorized or Manipulated file detected!")

# Test with your CID
check_integrity("QmSkytMDFSRa5XmxmbJGspzXTmREUWZFL2WJxn4Tist2hq")