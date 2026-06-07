# Valkey Ranking

Valkey(Redis 호환)의 **Sorted Set** 자료구조를 사용해 게임 랭킹 보드를 구현한 예제입니다.

## 사용한 자료구조: Sorted Set (ZSet)

`ranking.py`는 랭킹 데이터를 저장하기 위해 Valkey의 **Sorted Set**을 사용합니다.

- **키(Key)**: `game:rank`
- **멤버(Member)**: 플레이어 식별자 (예: `player:1`)
- **스코어(Score)**: 플레이어의 점수

Sorted Set은 각 멤버에 점수(score)를 부여하고, 그 점수를 기준으로 자동 정렬을 유지하는 자료구조입니다. 점수 기반 조회와 순위 계산이 빠르기 때문에 랭킹 보드 구현에 적합합니다.

| 특성 | 설명 |
| --- | --- |
| 멤버 유일성 | 동일 멤버는 중복 저장되지 않고 점수만 갱신됩니다 |
| 자동 정렬 | 점수를 기준으로 항상 정렬된 상태를 유지합니다 |
| 순위 조회 | 특정 멤버의 순위를 O(log N)에 조회할 수 있습니다 |
| 범위 조회 | 상위 N명 등 범위 기반 조회가 효율적입니다 |

## 사용한 명령어(메서드)

| 메서드 | 설명 |
| --- | --- |
| `zadd(key, {member: score})` | 멤버와 점수를 추가하거나 갱신합니다 |
| `zrevrange(key, start, stop, withscores=True)` | 점수 내림차순으로 범위 내 멤버를 조회합니다 (상위 랭킹) |
| `zrevrank(key, member)` | 점수 내림차순 기준 멤버의 순위를 조회합니다 (0-based) |
| `zscore(key, member)` | 특정 멤버의 점수를 조회합니다 |

## 동작 흐름

1. `zadd`로 각 플레이어의 점수를 Sorted Set에 누적/갱신합니다.
2. `zrevrange`로 점수가 높은 상위 10명을 순위, 닉네임, 점수와 함께 조회합니다.
3. `zrevrank` + `zscore`로 특정 플레이어 본인의 순위와 점수를 조회합니다.
   - `zrevrank`는 0부터 시작하므로 표시할 때 `+1` 합니다.

## Valkey 서버 실행 (Docker)

Valkey 서버를 Docker로 실행하고 관리하는 명령어입니다.

```bash
# Valkey 컨테이너 실행 (포트 6379 노출)
docker run -d --name valkey -p 6379:6379 valkey/valkey:8

# 데이터 영속화(볼륨 마운트)와 함께 실행
docker run -d --name valkey -p 6379:6379 -v valkey-data:/data valkey/valkey:8

# 컨테이너 중지
docker stop valkey

# 컨테이너 시작
docker start valkey

# 컨테이너 강제 삭제
docker rm -f valkey
```

| 명령어 | 설명 |
| --- | --- |
| `docker run -d --name valkey -p 6379:6379 valkey/valkey:8` | Valkey 8 컨테이너를 백그라운드로 실행하고 6379 포트를 호스트에 매핑합니다 |
| `docker run -d --name valkey -p 6379:6379 -v valkey-data:/data valkey/valkey:8` | `valkey-data` 볼륨을 `/data`에 마운트해 데이터를 영속화합니다 |
| `docker stop valkey` | 실행 중인 컨테이너를 중지합니다 |
| `docker start valkey` | 중지된 컨테이너를 다시 시작합니다 |
| `docker rm -f valkey` | 컨테이너를 강제로 삭제합니다 |

## 실행 방법

이 프로그램은 가상환경(venv)에서 실행하는 것을 권장합니다.

### 1. 가상환경 생성 및 활성화

```bash
# 가상환경 생성
python3 -m venv venv

# 가상환경 활성화 (macOS / Linux)
source venv/bin/activate
```

### 2. 의존성 설치 및 실행

```bash
pip install valkey   # 또는 pip install redis
python ranking.py
```

### 3. 가상환경 비활성화

작업이 끝나면 가상환경을 빠져나옵니다.

```bash
deactivate
```

| 명령어 | 설명 |
| --- | --- |
| `python3 -m venv venv` | `venv` 디렉터리에 가상환경을 생성합니다 |
| `source venv/bin/activate` | 가상환경을 활성화합니다 (macOS / Linux) |
| `deactivate` | 활성화된 가상환경을 빠져나옵니다 |

> Valkey(또는 Redis) 서버가 `localhost:6379`에서 실행 중이어야 합니다.
