'''
컬랙션(Collections)
데이터를 묶음의 형식으로 체계적인 방식으로 관리하는 자료구조

1. 리스트(list)
2. 튜플(tuple)
3. 세트(set)
4. 딕셔너리(dictionary)
'''
# 리스트(list)
'''
- 데이터의 추가 수정 삭제가 가능하다.
- 순서가 보장되어 있는 구조이다. -> 인덱싱과 슬라이싱
- 데이터의 중복 저장이 가능하다.
- 리스트는 대괄호[]로 표현된다.
'''
li = [10, 20, 30, 40, 50]
print(li, type(li))
#추가
li.append(60)   # 리스트의 가장 마지막에 데이터를 추가한다.
print(li)

# 삭제: 값을 주어 삭제 ---> remove
li.remove(60)

# 삭제: 순번을 주어 삭제 ---> pop
li.pop(0)
print(li)

# 인덱스(index): 순번, 항상 0부터 시작
print(li[0])
print(li[1])
print(li[-1])

# 수정
li[0] = 15
print(li)

# 삽입(중간에 끼워넣기)
li.insert(1, 20)    #1번 인덱스 위치에 20을 삽입
print(li)

li.append(20)   # 중복 데이터 저장 가능
print(li)

print(li[1:5])
print(li[:4])   # 0 ~ 4-1번째까지 자름
print(li[4:])   # 4 ~ 끝까지 자름

li = ['Hello', 3.14, 100, True]
print(li)

li = [50, 20, 30, 10, 40]
li.sort()   # 오름차순 정렬-> list의 값들의 순서를 변경한다.
print(li)
li.sort(reverse=True)   # 내림차순 정렬
print(li)
print(len(li))  # li에는 5개의 아이템이 있다.

# 빈리스트 만들기
li = []
li = list()
print(len(li))



# 튜플
'''
- 리스트와 같이 데이터의 순서를 보장한다 -> 인덱싱과 슬라이싱이 가능하다.
- 튜플은 파이썬에서 소괄호()로 표현된다.
- 데이터의 추가, 수정, 삭제가 불가능하다.
- 원본 그대로임을 보장하기 위해 사용한다.
- 데이터의 분할 합병 기능을 지원한다.
'''
tp = (1,2,3,4,5,)
print(tp, type(tp))
print(tp[0])    # 1
print(tp[-1])   # 5
print(tp[:4])   # (1, 2, 3, 4)
print(tp[4:])   # (5,)
print(len(tp))
tp.count(1) # tp안에 1이 몇개 있는가?
tp.index(1) # tp안에 1이라는 데이터가 몇 번째 인덱스에 위치하는가?

# 튜플의 분할기능
tp = (1,2,3,)
n1, n2, n3 = tp
print(n1, n2, n3)

# 튜플의 병합
tp = 'a', 'b', 'c', 'd'
print(tp)

li = [10, 20, 30, 40, 50]
tp = tuple(li)
print(id(li))
print(id(tp))
li.append(10)
print(li)
print(tp)

# 세트(set)
'''
- 데이터의 추가, 수정, 삭제가 가능하다.
- 중괄호{}로 표현된다.
- 순서를 보장하지 않는다 -> 인덱싱, 슬라이싱이 불가하다.
- 중복데이터를 허용하지 않는다.
- 본질이 집합이다!!
'''

s = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}
print(s, type(s))
# print(s[0])

# 데이터 추가
s.add(15)
print(s)

# 삭제: 데이터를 지정하여 삭제한다.
s.remove(20)

# 수정: 수정할 데이터를 삭제하고 새로운 데이터를 입력한다
s.remove(80)
s.add(110)  # 80 ---> 110으로 수정
print(s)
s.add(110)
s.add(110)
s.add(110)
print(s)

li = [1,1,1,2,2,2,2,3,3,4,5,6]
print(li)

# list를 이용하여 set를 생성한다.
s = set(li)
print(s)
print(li)

s1 = {10, 20, 30, 40, 50}
s2 = {40, 50, 60, 70, 80}
s3 = s1.union(s2)   # s1을 주체로하여 s2를 합집합처리하여 결과를 s3에 대입
print(s3, type(s3))

s3 = s1.intersection(s2)    # s1을 주체로하여 s2를 교집합하여 결과를 s3에 대입
print(s3)

s3 = s1.difference(s2)  # s1에서 s2에 해당하는 아이템들을 제거하여 s3에 대입
print(s3)

s3 = s2.difference(s1)  # s2에서 s1에 해당하는 아이템들을 제거하여 s3에 대입
print(s3)

print(s1)
print(s2)

# s1.intersection_update(s2)
# print(s1)
# print(s2)

s1.difference_update(s2)
print(s1)

s = set()   # 빈 세트

# 딕셔너리(dict)
'''
데이터를 키(key)와 값(value)의 쌍(couple)의 형식으로 관리하는 자료구조, 키:밸류
파이썬에서 중괄호{}의 주인공은 딕셔너리이다.
:(콜론)으로 키와 값을 구분한다.
키는 절대로 중복될 수 없다, 값은 얼마든지 중복 가능하다.
데이터의 추가, 수정, 삭제가 가능하다!
'''
di = {'one':1, 'two':2, 'three':3}
di = {1:'하나', 2:'둘', 3:'셋', 1:'one', 'three':'셋'}

print(di, type(di), len(di))

# 추가: 딕셔너리에 없는 키를 주어 값을 대입하면 추가이다.
di[4] = '넷'
print(di)

# 수정: 이미 존재하는 키를 주어 값을 대입하면 수정이다.
di[1] = '하나'
print(di)

# 삭제:
di.pop('three')
print(di)

#
di = {'한글':'Korean', '자동차':'Car', '하나':'One', '도시':'City'}
print(len(di))
print(di['한글'])   # Korean

print(di.keys())
print(di.values())
print(di.items())

keys = list(di.keys())  # list형으로 변환
print(keys)
print(keys[2])

items = list(di.items())
print(items, type(items))
print(items[0], type(items[0]))

k, v = items[0]
print(k, v)

di = {
    '항목': ['수입', '관리비', '간식'],
    '금액': [10000, 100, 200]
}

li = [
    {'수입': 1000},
    {'관리비': 100},
    {'간식': 200}
]

i = 100
i = 200

# API ---> JSON(JavaScript Object Notation): 리스트 + 딕셔너리

# immutable: int, float, bool, str, tuple
# mutable: list, set, dict