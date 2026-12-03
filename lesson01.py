# 이 줄은 주석입니다.
# 주석은 파이썬 컴파일러가 해석하지 않습니다.
'''
이것도 주석입니다.
이것은 멀티라인 주석이어서
여러줄을 한번에 주석처리 할 수 있습니다
'''
# print('안녕하세요')
# print('안녕하세요')
# print('안녕하세요')
# print('안녕하세요')
# print('안녕하세요')
# print('안녕하세요')
# print('안녕하세요')

# 변수와 자료형(Variable and Data Type)

# 변수의 선언: 선언과 동시에 Data Type이 결정된다.
age = 35

# 변수의 사용: 반드시 먼저 변수를 선언해야 사용할 수 있다.
print('나이:', age, type(age)) # int: integer, 정수형

pi = 3.14
print('파이:', pi, type(pi)) # float: 실수형

name = "홍길동"
a = '강호동'
print('이름:', name, type(name)) # str: string, 문자열형

has_money = True
print('돈있나?', has_money, type(has_money)) # bool: boolean, 논리형

# None Type
dont_know = None
print(type(dont_know))

'''
변수 작성 규칙
1. 영문, 한글, 숫자 그리고 _(언더바)를 사용하여 작성할 수 있다.
2. 대소문자를 완벽하게 구분한다. name과 Name은 다른 변수
3. 숫자가 올 수 있지만 가장 앞에 올 수 없다. num3(O), 3Num(X)
4. 키워드를 사용할 수 없다. print(x), type(x)
5. 중간에 공백이 절대로 들어갈 수 없다!!! my name = '홍길동' (x)
'''

'''
변수명 작성 관행
1. 한글을 변수명으로 사용할 수 있지만 하지 않는다. 변수 = 10(x)
2. 변수명은 가급적 모두 소문자로만 구성한다.
3. 변수명만 보면 어떠한 데이터가 있는지 유추가 가능하도록 작성한다.
4. 길게 _ 를 붙여서 여러 단어로 구성해도 된다.
'''
