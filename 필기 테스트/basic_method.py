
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
for t, (r, c) in enumerate(path):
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