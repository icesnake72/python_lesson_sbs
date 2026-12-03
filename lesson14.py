import mymod as mm

if __name__ == '__main__':
    lotto = []  # 당첨번호  [1,2,3,4,5,6]
    user = {}   # 사용자 구매 번호
    '''
    {
        라인1 : [1,2,3,4,5,6], 1개, 꽝
        라인2 : [1,2,3,4,5,6], 3개, 4등
        라인3 : [1,2,3,4,5,6], 4개, 3등
        라인4 : [1,2,3,4,5,6], 5개, 2등
        라인5 : [1,2,3,4,5,6], 6개, 1등
    }
    '''    
    mm.make_random_lotto(lotto)
    mm.print_primary_lotto(lotto)
    
    user = mm.make_user_lotto()
    for k, v in user.items():
        count, rank = mm.match_lotto_numbers(lotto, v)
        mm.print_lotto(k, v, count, rank)
    
    print('프로그램 종료!')
