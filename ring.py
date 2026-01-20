import hashlib

class HashRing:
    def __init__(self, nodes):
        self.ring = {}
        self.sorted_keys = []

        for node in nodes:
            self.add_node(node)

    def hash(self, key):
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    def add_node(self, node):
        node_hash = self.hash(node)
        self.ring[node_hash] = node
        self.sorted_keys.append(node_hash)
        self.sorted_keys.sort()

    def get_node(self, key):
        key_hash = self.hash(key)

        for node_hash in self.sorted_keys:
            if key_hash <= node_hash:
                return self.ring[node_hash]

        return self.ring[self.sorted_keys[0]]
    
    def get_nodes_for_key(self, key, replica_count=3):
        key_hash = self.hash(key)
        nodes = []

        for node_hash in self.sorted_keys:
            if key_hash <= node_hash:
                start_index = self.sorted_keys.index(node_hash)
                break
        else:
            start_index = 0

        for i in range(replica_count):
            idx = (start_index + i) % len(self.sorted_keys)
            nodes.append(self.ring[self.sorted_keys[idx]])

        return nodes

