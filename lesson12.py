import mymod as mm  # mymod의 별칭을 mm으로 부여함
# import 모듈명 [as 별칭]

from mymod import sum, avg
# from 모듈명 import 함수명1, 함수명n...(변수명, 클래스명)

import random, os, sys, math, datetime, re
# import requests     # pip로 설치한 외부 모듈을 불러올 수 있다.


# 프로그램의 시작점(Entry Point)
if __name__ == '__main__':
    total = sum(10, 20, 30, 40, 50)
    avgr = avg(10, 20, 30, 40, 50)
    mm.print_values(10, 20, 30, 40, 50)

    print(f'합계: {total}, 평균:{avgr}')

    '''
    10 20 30 40 50
    합계: xx, 평균:xx
    '''