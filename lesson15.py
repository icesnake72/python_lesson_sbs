'''
숫자 야구 게임
952 (o), (111, 112, 221, 121 안됨)

내가 말하는 숫자
123
답: 1볼, 1개맞았지만 자리수가 다름

972
답: 2스트라이크

927
답: 1스트라이크 1볼

529
답: 3볼

147
답: 노볼
'''
import random

class BaseballNumber:
    def __init__(self):
        self.number = random.sample(range(1, 10), k=3) # 1 ~ 9사이의 난수 3개를 생성

    def __repr__(self):
        li = [ str(s) for s in self.number ]    # self.number의 원소들을 문자열로 변환
        return ''.join(li)  # li의 원소들을 하나의 문자열로 이어붙이기
    
    def validation(self, q:int):
        '''q가 비교가 가능한 포맷으로 들어왔는지 검증'''
        if not isinstance(q, int):  # q가 정수인지 검증
            return False

        # 3자리인지?
        s = str(q)
        if len(s) != 3:     # q가 3자리 숫자인지 검증
            return False    

        # 각 자리수가 다 다른지?
        return (s[0] != s[1]) and (s[0] != s[2]) and (s[1] != s[2])
    
    def query(self, q:int):
        '''self.number와 q를 비교하여 힌트(ex, 1strike 1ball 등)을 반환한다'''
        assert(self.validation(q))  # q가 검증을 통과하지 못하면 에러가 발생됨
        li = [ int(n) for n in str(q) ] # 3자리 정수를 리스트형태로 변환

        strike, ball = 0, 0     # 반환할 변수를 0으로 초기화        
        for i, n in enumerate(li):  # i는 n의 인덱스
            if n in self.number:    # n이 self.number에 존재한다면
                idx = self.number.index(n)  # self.number에서 n의 인덱스를 idx에 저장함
                if i == idx:
                    strike += 1     # n이 self.number에 있으면서 인덱스도 같으면 strike증가
                else:
                    ball += 1   # n이 self.number에 있으면서 인덱스가 서로 다르면 ball증가

        return f'{strike}스트라이크, {ball}볼', strike==3


if __name__ == '__main__':
    com_num = BaseballNumber()
    while True:
        user = int(input('3자리 숫자를 입력하세요 >>> '))
        output, result = com_num.query(user)
        print(com_num, output, result)
        if result:
            break
        
    # print(f'{}번만에 정답!!!')



    # if com_num.query('123'):
    #     print('올바름')
    # else:
    #     print('잘못됨')

    # if com_num.query(232):
    #     print('올바름')
    # else:
    #     print('잘못됨')

    # if com_num.query(23):
    #     print('올바름')
    # else:
    #     print('잘못됨')

