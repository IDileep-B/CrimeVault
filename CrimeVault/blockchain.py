import json
from hashlib import sha256
from datetime import datetime

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(datetime.now())
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.generate_hash()

    def generate_hash(self):
        block_string = json.dumps({
            'index': self.index,
            'timestamp': self.timestamp,
            'data': self.data,
            'previous_hash': self.previous_hash
        }, sort_keys=True)

        return sha256(block_string.encode()).hexdigest()
    
class blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, {'message': 'Genesis Block'}, '0')
    
    def add_block(self, data):
        previous_block = self.chain[-1]
        new_block = Block(len(self.chain), data, previous_block.hash)
        self.chain.append(new_block)

    def verify_chain(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            if current_block.previous_hash != previous_block.generate_hash():
                return False 
        return True
    
    def search_by_aadhar(self, aadhar):
        for block in self.chain:
            if isinstance(block.data, dict):
                if block.data.get('aadhar') == aadhar:
                    return block.data
        return None
    def get_blocks(self):
        records = []

        for block in self.chain[1:]:
            records.append(block.data)

        return records
    