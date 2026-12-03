import random, os, datetime

def comprehension():
    li = [ n*1.5 for n in range(1, 6) ]
    lotto = [ random.randint(1, 45) for _ in range(6) ]
    print(li)
    lotto.sort()    # 정렬시키기
    print(lotto)    # 정렬된 lotto 리스트를 출력함

# list 만들기 : 1부터 100사이의 정수들 중 3의 배수인 숫자만 리스트에 저장하세요
# comprehension for문으로 코드를 작성하세요
def multi_three(count:int):
    ''' 
    1 ~ 100사이의 모든 정수들 중 3의 배수에 해당하는 숫자를 
    무작위로 count 개 뽑아서 반환하기    
    '''
    li = [n for n in range(1, 101) if n%3==0 ]    
    return random.choices(li, k=count)


def datetime_test():
    # datetime모듈의 datetime이라는 클래스의 now()라는 메서드를 호출함
    print(datetime.datetime.now())  # 현재 시간 출력하기
    print(datetime.datetime.now().strftime("%Y년 %m월 %d일, %H시 %M분 %S초"))    
    one_year_ago = datetime.datetime(2025, 11, 10)
    delta = datetime.datetime.now() - one_year_ago
    print(f'{delta.days}일이 지남')

    wife_birthday = datetime.datetime(2026, 12, 17)
    delta = wife_birthday - datetime.datetime.now()
    print(f'{delta.days}일({delta.seconds}초) 남음')

def random_test():
    print('랜덤정수:', random.randint(1, 45))
    lotto = []  # lotto라는 이름의 리스트
    for _ in range(6):
        lotto.append(random.randint(1, 45))
    print(lotto)    # 중복된 숫자가 보일 수 있음

    lotto = random.sample(range(1, 46), k=6)    
    print(lotto)    # 중복된 숫자가 보일 수 없음


if __name__ == '__main__':
    # random_test()
    # comprehension()
    # print(multi_three(3))
    print(random.random())
    datetime_test()

