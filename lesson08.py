for _ in range(5):
    for _ in range(5):
        print('*', end='')

    print()

for dan in range(2, 10):
    for gop in range(1, 10):
        print(f'{dan} x {gop} = {dan * gop}')
    
    print()

# Nc t mt y
i = 0
s = 'Nice to meet you'
for c in s:
    if c in 'aeiou':        
        i += 1
        continue    # 처리를 반복문의 시작지점으로 즉시 이동시킴
        

    print(c, end='')

print()
# 문제: 다음 주어지는 리스트에서 for 반복문을 이용하여 모든 원소들의 합과 평균을 구하여 출력하세요
li = [10, 9, 5, 3, 10, 4, 7]

# 합: 정수
# 평균: 실수
tot = 0
for n in li:
    tot += n

print(f'{"합계":>5}: {tot}')    # :>5 , 5칸 확보후 오른쪽 정렬하여 출력
print(f'평균:{tot / len(li):.4f}') # {데이터: 데이터를 출력할 포맷팅}

