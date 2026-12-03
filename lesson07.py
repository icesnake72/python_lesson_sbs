'''
반복문(while, for)

for 반복문

iterable(반복 가능한 객체): list, tuple, set, dict, str, range, numpy..
for 변수 in 반복 가능한 객체:
'''

li = [10, 20, 30, 40, 50]
for num in li:
    print(num, end='\t')

print() # 줄바꿈, end='\n'

s = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}
for num in s:
    print(num, end='\t')

print() # 줄바꿈, end='\n'
s = 'Hello Python'
for c in s:
    print(c, end='\t')

print()

di = {'car':'자동차', 'grape':'포도', 'apple':'사과'}
for k in di:
    print(f'{k} ---> {di[k]}', end='\t')

print()
for v in di.values():   # value들만 가져온다. di.keys()
    print(v, end='\t')

print()
for k, v in di.items():  # dict.items(): 키와 값을 튜플로 묶어서 전달한다.
    # print(item[0], item[1]) # 인덱스로 튜플을 분해시킴
    print(k, v, end='\t')


# 문제: 주어진 영문 문자열을 모두 대문자로 바꿔서 한줄에 한글자씩만 출력하세요
s = 'Nice to meet you'
for c in s:
    print(c.upper())    # 가져온 문자열(한글자)를 대문자로 수정한뒤 출력한다.   # upper() <-> lower()

# 문제: 주어진 영문 문자열에서 모음(aeiou)을 제외한 문자들만 출력하세요
# 출력 형식: Nc t mt y
for c in s:
    if c not in 'aeiou':    # c가 'aeiou'에 포함되지 않았다면 
        print(c, end='')    # c를 출력함

print()

li = ['삼성', '현대', 'LG', '애플', '테슬라']
'''
1: 삼성
2: 현대
3: LG
...
'''
for idx, val in enumerate(li):  # enumerate
    print(f'{idx+1}: {val}')

print('='*30)

s = {'삼성', '현대', 'LG', '애플', '테슬라'}
for idx, val in enumerate(s):  # enumerate: 반복 순번(기수)을 0부터 준다, 뒤에는 데이터
    print(f'{idx+1}: {val}')


li1 = ['반','이름', '국어', '영어', '수학']
li2 = [1, '홍길동', 100, 90, 80]

print(f'li1의 길이: {len(li1)}')
print(f'li2의 길이: {len(li2)}')

for col, val in zip(li1, li2):  # li1과 li2를 순서대로 묶어서 튜플로 반환한다.
    print(f'{col}: {val}')

print('='*30)

# range
for i in range(5):      # range(n): 0부터 시작해서 n번 반복 시켜라
    print(i, end='\t')

for i in range(1, 5):   # range(s, n): s부터 시작해서 n-1까지만 반복 시켜라
    print(i, end='\t')

print()
print('='*30)

# 문제: for문을 이용하여 1부터 10까지의 합을 구하여 출력하세요
tot = 0
for i in range(1, 11, +1):
    tot += i

print(f'1부터 10까지의 합: {tot}')

# 2   4   6   8   10
for i in range(2, 11, 2):   # range(start, end, step): end를 포함시키려면 end+1값을 주어야 함
    print(i, end='\t')

print()

# 문제: 10 9 8 7 6 5 4 3 2 1 이와같이 출력하는 코드를 작성하세요
for i in range(10, 0, -1):   # range(start, end, step): end를 포함시키려면 end+1값을 주어야 함
    print(i, end='\t')

