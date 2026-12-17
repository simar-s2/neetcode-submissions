class MyHashMap:

    def __init__(self):
        self.bucket_count = 1009
        self.buckets = [[] for _ in range(self.bucket_count)]

    def get_bucket_index(self, key: int):
        return key % self.bucket_count

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[self.get_bucket_index(key)]
        for pair in bucket:  # look through pairs in this bucket
            if pair[0] == key:  # key already exists
                pair[1] = value  # update the value
                return
        bucket.append([key, value]) 

    def get(self, key: int) -> int:
        # Go to the key's bucket and look for the key.
        # Return its value if found, otherwise return -1.
        bucket = self.buckets[self.get_bucket_index(key)]  # get the right bucket
        for pair in bucket:  # look through pairs in this bucket
            if pair[0] == key:  # found the key
                return pair[1]  # return its value
        return -1  # key not in map
        
    def remove(self, key: int) -> None:
        bucket = self.buckets[self.get_bucket_index(key)]
        for index in range(len(bucket)):  # look through pairs by position
            if bucket[index][0] == key:  # found the key
                bucket.pop(index)  # delete the pair
                return
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)