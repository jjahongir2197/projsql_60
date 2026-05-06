def get_shard(user_id):
    if user_id % 2 == 0:
        return "DB_1"
    return "DB_2"

print(get_shard(10))
print(get_shard(11))
