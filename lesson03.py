'''
문자열(string)과 입력함수
'''

num = 3.5   # float
num = '3.5' # string(str), 문자열

num1 = 3
num2 = 5

# num1 = input('첫번째 정수를 입력하세요 >>> ')
# num2 = input('두번째 정수를 입력하세요 >>> ')
# print( num1 + num2 ) # print( 8 )

# 문자열의 기능
s = 'Hello World'

# 문자열의 인덱싱: 무조건 []대괄호를 사용한다.
print(s[6]) # W
print(s[0]) # H
print(s[-1])    # 음수 인덱싱을 지원한다.
print(s[-3])

# 문자열의 슬라이싱: 문자열[시작인덱스 : 끝인덱스+1]
print( s[1:5] )
print( s[:5] )  # 시작인덱스가 0이면 생략 가능
print( s[6:] )  # 6번 인덱스부터 끝까지 잘라내기, 마지막 인덱스는 보통 생략한다.

# 문자열의 길이 구하기
print( len(s) )

# 문자열의 보간(String Interpolation)
# name = input('이름을 입력하세요 >>> ')
# age = input('나이를 입력하세요 >>> ')

# s = f'안녕하세요 내 이름은 {name}이고 나이는 {age}살입니다.'
# print(s, type(s))

# 문제) 상품명과 가격을 입력받아서 아래 형식과 같이 출력하세요
# XXXXX의 가격은 XXXXX원 입니다.
# prod = input('상품명을 입력하세요 >>> ')
# price = int(input('가격을 입력하세요 >>> '))
# print(f'{prod}의 가격은 {price+1000}원 입니다.')

# 형변환(Typecasting)
# 형변환은 모든게 가능하지 않다. 주의하여 사용해야 한다!!!
price = int('1000') # 문자열(str)타입을 정수형(int)타입으로 변환해준다.
# price = int('천') # error
pi = float('3.14')

# 문자열형을 논리형으로 변환
ok = bool('True')
print(ok, type(ok))

ok = bool('False')
print(ok, type(ok))

ok = bool(0)
print(ok, type(ok))

ok = bool(0.0)
print(ok, type(ok))

ok = bool('')   # 빈문자열(Empty String)
print(ok, type(ok))

s = str(1000)   # 정수형 데이터를 문자열형으로 변환
print(s, type(s))

print('프로그램 종료')