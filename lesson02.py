'''
출력문(출력함수) : print()

coding > programming
'''

print(100)

age = 50
print(age)

# 변수의 선언
name = '홍길동'
address = '수원시 권선구'
price = 10000
dist = 45.195

print(100, age, '나이')
print('안녕하세요, 내 이름은', name, '입니다')
print('주소는', address, '이고', '거리는', dist, 'km입니다')

print(1,2,3,4,5,6,7,8,9,10)
print(1,2,3,4,5,6,7,8,9,10, sep='-')
print(1,2,3,4,5,6,7,8,9,10, sep=' and ')
print(1,2,3,4,5,6,7,8,9,10, sep=',')

print(1,2,3,4,5, sep='***', end=':')
print(6,7,8,9,10, sep='***', end=' ')
print(11, 12)

# 제어문자: 커서를 제어하는 특별한 기능을 갖는 문자
# \n: 커서를 다음줄 첫번째칸으로 이동시킴
# \t: tab만큼 커서를 우측으로 이동시킴
# \r: 커서를 현재줄 첫번째 열로 이동시킴
# \b: backspace기능
