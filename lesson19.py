# 잔액부족 에러를 정의함
class NotEnoughBalanceError(RuntimeError):
    def __init__(self):
        super().__init__('잔액이 부족합니다.')

# 출금액 이상 에러
class InvalidAmountError(RuntimeError):
    def __init__(self):
        super().__init__('출금액을 정상적으로 입력하세요.')


class BankAccount:
    company = '한국은행'    # 클래스 변수

    def __init__(self, number:str, balance:int):
        self.number = number        # 인스턴스 변수
        self.balance = balance

    def income(self, amount:int):
        self.balance += amount

    def withdraw(self, amount:int):
        '''
        출금기능: self.balance(잔액)가 amount(출금액)보다 크거나 같아야 한다.
        성공하면 잔액과 출금액을 반환한다.
        '''
        # 예외를 유발시킴
        if self.balance < amount:       
            # raise Exception객체     
            raise NotEnoughBalanceError()

        if amount == 0:
            raise InvalidAmountError()

        self.balance -= amount
        return self.balance, amount # 정상적인 경우에는 여기서 빠져나감

        



    def show_info(self):
        print(f'{self.number}계좌의 잔고는 {self.balance:,}원 입니다.')

    # object 클래스의 메서드 재정의(override)
    # BankAccount 객체를 출력하면 계좌번호:xxxxxx, 잔고:xxxx원 와 같이 나오도록 지원하세요
    def __repr__(self):
        return f'계좌번호:{self.number}, 잔고:{self.balance:,}원'

    # BankAccount 객체를 서로 비교했을때 계좌번호와 잔고가 같다면 
    # 서로 같은 계좌임을 인정하는 코드를 추가하세요
    def __eq__(self, target):
        assert(isinstance(target, BankAccount))  # target이 BankAccount의 인스턴스가 아니면 AssertionError를 유발시킴
        return self.number == target.number and self.balance == target.balance

    def __add__(self, other):
        assert(isinstance(other, BankAccount))
        ret = BankAccount('', self.balance + other.balance)
        return ret

    def __sub__(self, other):
        assert(isinstance(other, BankAccount))
        ret = BankAccount('', self.balance - other.balance)
        return ret


if __name__ == '__main__':
    ba1 = BankAccount('12345', 1000)    # 초기 예금액 1000원
    try:
        ba1.withdraw(3000)  # 출금 3000원 시도
        print(ba1)
    except (NotEnoughBalanceError, InvalidAmountError) as e:
        print(e)