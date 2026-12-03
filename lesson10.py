'''
함수(Function)

& : 엠퍼센드
| : 파이프라인
'''

def subtract(n1:int|float, n2:int|float):
    return n1 - n2


def greet(to:str, msg:str='안녕하세요'):
    '''
    default parameter: 기본값이 정해져 있고, 호출부에서 전달하지 않으면 기본값을 사용한다
    default parameter는 반드시 우측끝부터 채워와야 한다.
    '''
    print(f'{to}님, {msg}')

# 1부터 until까지의 합과 평균을 구하는 함수를 정의하세요, 
# 이때 until에 값을 전달하지 않으면 기본값으로 100을 입력받도록 작성하세요
# 합과 평균을 각각 반환하도록 정의하세요
def my_sum(until:int=100):
    '''1부터 until까지의 합을 구하여 결과를 반환하는 함수''' # doc-string
    total = 0
    for n in range(1, until+1): 
        total += n

    return total

# 이름과 나라를 입력받아서 다음과 같이 출력하는 함수를 정의하세요
# 손흥민 ---> 대한민국
# 메시 ---> 아르헨티나
# 이때 나라를 입력하지 않으면 기본적으로 대한민국을 출력하도록 함수를 정의하세요
def print_player(name:str, country:str='대한민국'):
    print(name, country, sep=' ---> ')


def name_to_sir_name(name:str): # 홍길동
    return name[0], name[1:]



def total_avg(li:list):
    '''
    리스트 li의 값들의 합과 평균을 구하여 각각 반환하는 함수
    '''
    total = 0
    for n in li:
        total += n

    # 다중 반환 기능의 본질은 튜플(tuple)을 반환하는 것이다!
    return total, total / len(li)


def print_values(*numbers:int|float|str):
    # *매개변수이름: 가변 길이 매개변수 --> 이것의 본질은 튜플이다!!!
    for n in numbers:
        print(n, end='\t')

    print()


def print_team(*players:str, team:str):
    print(f'팀 이름: {team}')
    for name in players:
        print(name)

'''
팀 이름: 대한민국
손흥민
이강인
황희찬
김민재
'''

def min_max(*values:int|float):
    '''
    최대값과 최소값을 구하여 반환하는 함수를 정의하세요
    '''
    min = values[0]
    max = values[0]
    for n in values:
        if n > max:
            max = n

        if n < min:
            min = n

    return min, max






print(subtract(10, 3))
print(subtract(11.3, 10))
print(subtract(n2=3, n1=10))    # 네임드 매개변수 호출(named parameter)

greet('홍길동')
greet('아이유')
greet('손흥민')
greet('짱구', '안녕')
greet('James', 'Hello')

print_player('손흥민')

n = 1,2,3,4,5,6     # 튜플생성
print(type(n))

n1, n2, n3 = 1,2,3
print(type(n1), type(n2), type(n3))

mok, nam = divmod(10, 3)
print(mok, nam)

print(name_to_sir_name('홍길동'))
sir, name = name_to_sir_name('홍길동')
print(name, sir)


print(total_avg([4,5,6,7,8,9]))
print(total_avg([10, 20, 30, 40,50]))


print_values(1,2,3,4,5,6,7,8,10)


print_team('손흥민', '이강인', '황희찬', '김민재', team='대한민국')

min, max = min_max(10, 5, 3, 7, 8, 9, 1)
print(f'min={min}, max={max}')

