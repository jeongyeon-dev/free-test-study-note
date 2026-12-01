
# 값 누적에 활용: 먼저 get한 다음 괄호 안에 default 값 설정
dic = {}
key = 'key'
dic[key] = dic.get(key, 0) + 1

# dic에서 아얘 삭제하는 법
dic.pop(key)

# dic을 key 기준으로 정렬하기: 오름차순.. 새로운 정렬된 dic의 key를 반환한다
sorted_dic = sorted(dic)


# 빈 배열 만들기: 0
arr = [0 for _ in range(10)]

# 3항식
x = 10
result = "짝수" if x % 2 == 0 else "홀수"


# 올림.. 반대로 내림은 math.floor
import math
result = math.ceil((334 - 180) / 10)

# 튜플을 언패킹 하는 것: enumerate
path = [(1, 1), (2, 1), (3, 1)]
for t, (r, c) in enumerate(path):     # => 여기서 t는 값이 없음에도, 0부터 세는 sequence로서 작용을 한다
    print(t, r, c)



# 백트래킹: def solution 함수 안에 있을 때.. 예시
def solution(nums):
    answer = []

    def backtrack(depth, path):
        if depth == 2:
            answer.append(path[:])
            return

        for num in nums:
            if num in path:
                continue

            path.append(num)
            backtrack(depth + 1, path)
            path.pop()

    backtrack(0, [])

    return answer


# cannot access local variable 'maxDepth' where it is not associated with a value 문제..
# 아래와 같이 별개의 변수로 판단하려는 경향이 python에 있다
def solution():
    maxDepth = 0           # 변수 A

    def backtrack(depth):
        maxDepth = 3       # 변수 B
# 해결책..
def solution():
    maxDepth = 0           # 변수 A

    def backtrack(depth):
        nonlocal maxDepth  # => 바깥에 변수 A가 있음을 알림
        maxDepth = 3       # 변수 A로 판별


# 정렬하기: 2차원 배열.. 그냥 sorted라고 하면 1 번째 요소 오름차순으로 정렬이 된다.  
arr = [[1, 30], [2, 10], [3, 20]]
arr.sort(key=lambda x: x[1])
arr.sort(key=lambda x: x[1], reverse=True)  # => 요건 내림차순
arr.sort(key=lambda x: (x[1], x[0]))        # => 첫 번째 요소가 같으면 두 번째 요소로 오름차순

result = sorted(arr, key=lambda x: x[1])    # => 원본을 유지하고 result에 정렬된 것을 반환


# deque 사용법. 자꾸 까먹어서 정리하자
from collections import deque
dq = deque()
dq.append(4)

peek_first = dq[0]
peek_last = dq[-1]

dq.popleft() 


# set 사용하기
s = set()

s.add(3)       
s.discard(10)    
s.remove(2)     

if "apple" in s:   # => set에 있는지 판별
    print("true")


# heapq
import heapq

hq = []
hq[0]     # => 가장 작은 값: 가장 앞에 있는 값

smallest = []
smallest_num = 0 if not smallest else smallest[0]  # => 없을 경우 ! 이 아닌 not을 붙인다