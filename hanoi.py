def hanoi(n, start, end, auxiliary):
    """
    n: 원판의 개수
    start: 시작 기둥
    end: 목적지 기둥
    auxiliary: 보조 기둥
    """
    if n == 1:
        print(f"원판 1을 {start}에서 {end}로 이동")
        return

    # 1. 가장 큰 원판을 제외한 n-1개를 보조 기둥으로 이동
    hanoi(n - 1, start, auxiliary, end)
    
    # 2. 가장 큰 원판을 목적지 기둥으로 이동
    print(f"원판 {n}을 {start}에서 {end}로 이동")
    
    # 3. 보조 기둥에 있던 n-1개를 목적지 기둥으로 이동
    hanoi(n - 1, auxiliary, end, start)

# 실행 예시: 원판 3개를 1번 기둥에서 3번 기둥으로 이동
n = 3
hanoi(n, '1번 기둥', '3번 기둥', '2번 기둥')