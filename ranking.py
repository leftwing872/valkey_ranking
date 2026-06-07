import valkey  # pip install valkey  (또는 import redis)

r = valkey.Valkey(host="localhost", port=6379, decode_responses=True)

KEY = "game:rank"

# 점수 누적
r.zadd(KEY, {"player:1":11})
r.zadd(KEY, {"player:2":12})
r.zadd(KEY, {"player:3":13})
r.zadd(KEY, {"player:4":14})
r.zadd(KEY, {"player:5":15})
r.zadd(KEY, { "player:6":16})
r.zadd(KEY, { "player:7":17})
r.zadd(KEY, {"player:8":18})
r.zadd(KEY, { "player:9":19})
r.zadd(KEY, {"player:10":111})

# 상위 10명 조회 (순위, 닉네임, 점수)
top = r.zrevrange(KEY, 0, 9, withscores=True)
for idx, (member, score) in enumerate(top, start=1):
    print(f"{idx}위  {member}  {int(score)}점")

# 특정 플레이어 본인 순위 + 점수
def my_rank(member):
    rank = r.zrevrank(KEY, member)   # 0-based → +1 해서 표시
    score = r.zscore(KEY, member)
    return (rank + 1, int(score)) if rank is not None else None

print(my_rank("player:4"))  # (2, 100)