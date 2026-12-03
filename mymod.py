'''
이것은 직접 만든 모듈입니다  
다음과 같은 함수가 있어요  
sum()  
avg()  
print_values()  
doc-string은 마크다운(Mark-down)형식으로 만들어 놓는다.
'''
import random

def sum(*args:int|float): # (1,2,3,4,5)
    tot = 0
    for n in args:
        tot += n
    return tot

def avg(*args:int|float):
    return sum(*args) / len(args)


def print_values(*args:int):
    '''    
    '''
    print(*args)


def make_random_lotto(li:list[int], start:int=1, end:int=45, count:int=6):
    tmp = random.sample(range(start, end+1), k=count)  # 임시 결과 만들기
    li.clear()  # list 비우기
    for n in tmp:
        li.append(n)    # 만들어진 임시 결과를 li에 저장하기

    s = set(li)  # li를 set로 변환
    assert(len(s) == count) # debug(디버그)
    
    li.sort()   # li 정렬하기


def make_user_lotto(start:int=1, end:int=45, count:int=6, line:int=5):
    di = {}
    for n in range(line):
        li = []
        make_random_lotto(li, start, end, count)
        key = f'라인{n+1:02d}'  # 라인01, 라인02, 라인03 ...
        di[key] = li    # 딕셔너리에 데이터를 추가함

    return di


def rank_count(count:int) -> str:
    match count:
        case 6: return '1'
        case 5: return '2'
        case 4: return '3'
        case 3: return '4'
        case _: return '꽝'

    # if count == 6:
    #     return '1'
    # elif count == 5:
    #     return '2'
    # elif count == 4:
    #     return '3'
    # elif count == 3:
    #     return '4'
    # else:
    #     return '꽝'


def match_lotto_numbers(lotto:list[int], user:list[int]) -> tuple[int, str]:
    count = 0
    for n in user:
        if n in lotto:  # 사용자 구매번호가 lotto에 있으면
            count += 1  # 카운트를 1 증가 시킴
    
    return count, rank_count(count)


def print_lotto(line:str, li:list[int], count:int=0, rank:str='꽝'):
    print(line, end=': ')
    for n in li:
        print(f'{n:02d}', end=' ')

    print(' | ', end=' ')
    print(f'{count}개', end=' ')
    print(f'{rank}', end='\n' if rank=='꽝' else '등\n')


def print_primary_lotto(li:list[int]):
    '''
    당첨번호를 받아서 아래와 같이 출력

    당첨번호: 01 02 03 04 05 06 
    ========================================    
    '''
    print('당첨번호:', end=' ')
    for n in li:
        print(f'{n:02d}', end=' ')
        
    print()
    print('='*40) 




print(f'mymod의 __name__의 값: {__name__}') # 무조건 실행되는 코드
if __name__ == '__main__':
    __m__ = sum(1,2,3,4,5)
    __a__ = avg(1,2,3,4,5)

    print_values(1,2,3,4,5)
    print(f'합계: {__m__}, 평균: {__a__}')
