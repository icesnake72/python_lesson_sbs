'''
객체지향형 프로그래밍(Object Oriented Programming, OOP)
'''
# num = 10
# pi = 3.14
# name = '홍길동'
# li = [1,2,3,4,5]
# di = {}
# print(num, type(num))
# print(name, type(name))
# print(li, type(li))

class Person:        
    def __init__(self, name:str, age:int, gender:str):
        '''
        클래스의 생성자(Constructor)
        '''        
        self.name = name
        self.age = age
        self.gender = gender

    def introduce(self):
        '''자기 자신을 소개하는 기능'''
        print(f'안녕하세요, 내 이름은 {self.name}이고, 나이는 {self.age}살입니다.')

    # def __repr__(self):
    #     return f'{self.name}'

    def __str__(self):
        return f'{self.name}({self.age})'

    def __eq__(self, target):
        # if not isinstance(target, Person):  # target이 Person클래스의 인스턴스인가?
        #     return False                    # 아니면 비교대상이 아니므로 거짓을 반환
        assert(isinstance(target, Person))  # target이 Person의 인스턴스가 아니면 AssertionError를 유발시킴
        return self.name == target.name and self.age == target.age and self.gender == target.gender



        


'''
class 이름은 BankAccount 입니다.
데이터 요소로 balance(잔액, int), number(계좌번호, str)를 갖습니다.
기능은 다음과 같습니다.
1. 잔액과 계좌번호를 입력으로 받는 생성자를 정의하세요, 내부의 데이터요소 잔액과 계좌번호 초기화
2. 입금 기능(income) 정의: amount(금액)을 받아서 balance를 증가시킵니다.
3. 출금 기능(withdraw) 정의: amount(금액)을 받아서 balance를 감소시킵니다.
4. 잔고 보기(show_info) 정의: 'xxxxxxxx계좌의 잔고는 xxxxxx원 입니다.' 를 출력

계좌번호 123456번의 잔액 1000원으로 ba1 만들기
계좌번호 abcdefg번의 잔액 2000원으로 ba2 만들기
각 계좌의 입금, 출금 기능 호출하기
각 계좌의 show_info() 기능 호출하기
'''
# BankAccount 클래스 정의
class BankAccount:
    company = '한국은행'    # 클래스 변수

    def __init__(self, number:str, balance:int):
        self.number = number        # 인스턴스 변수
        self.balance = balance

    def income(self, amount:int):
        self.balance += amount

    def withdraw(self, amount:int):
        self.balance -= amount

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
    num1 = int(10)
    num2 = int(20)

    hong = Person('홍길동', 10, '남자')
    son = Person('손흥민', 30, '남자')
    iu = Person('아이유', 20, '여자')
    hong.introduce()
    son.introduce()
    iu.introduce()

    '''BankAccount 객체 생성 '''
    ba1 = BankAccount('123456', 1000)
    ba2 = BankAccount('abcdef', 2000)
    print(f'ba1의 컴퍼니는 {ba1.company}이고 ba2의 컴퍼니는 {ba2.company}이다')
    print(f'BankAccount클래스의 컴퍼니는 {BankAccount.company}이다')
    
    print('BankAccount.company의 값을 국민은행으로 변경함')
    BankAccount.company = '국민은행'    # 클래스 변수를 수정함
    print(f'ba1의 컴퍼니는 {ba1.company}이고 ba2의 컴퍼니는 {ba2.company}이다')

    ba1.company = '우리은행'    # 클래스변수를 바꾼게 아니고, ba1만 company라는 변수를 새로 만듬
    print(f'ba1의 컴퍼니는 {ba1.company}이고 ba2의 컴퍼니는 {ba2.company}이다')
    print(f'BankAccount클래스의 컴퍼니는 {BankAccount.company}이다')   


    ba1.income(5_000)
    ba2.income(3_000)

    ba1.withdraw(2000)
    ba2.withdraw(3000)

    ba1.show_info()
    ba2.show_info()

    print(ba1)
    print(ba2)
    if ba1 == ba2:
        print(f'{ba1}과 {ba2}는 같습니다')
    else:
        print(f'{ba1}과 {ba2}는 다릅니다')

    ba3 = ba1 + ba2
    print(ba3, type(ba3))

    # print(hong.name, hong.age, hong.gender)
    # print(son.name, son.age, son.gender)
    # print(iu.name, iu.age, iu.gender)

    # print(hong, type(hong))
    # print(son, type(son))
    # hong.name = '홍길동'
    # son.name = '손흥민'
    # iu.name = '아이유'

    