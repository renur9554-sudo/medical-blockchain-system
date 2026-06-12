import json, os
from config import BLOCKCHAIN_FILE

def init_blockchain():
    if not os.path.exists(BLOCKCHAIN_FILE):
        with open(BLOCKCHAIN_FILE, "w") as f:
            json.dump([], f)

def load_chain():
    with open(BLOCKCHAIN_FILE, "r") as f:
        return json.load(f)

def save_chain(chain):
    with open(BLOCKCHAIN_FILE, "w") as f:
        json.dump(chain, f, indent=4)

def add_block(filename, file_hash):
    chain = load_chain()
    prev_hash = chain[-1]["hash"] if chain else "GENESIS"
    block = {
        "index": len(chain),
        "file": filename,
        "hash": file_hash,
        "previous_hash": prev_hash
    }
    chain.append(block)
    save_chain(chain)

def verify_block(file_hash):
    chain = load_chain()
    return any(block["hash"] == file_hash for block in chain)
