# lesson16모듈로부터 Person, BankAccount 클래스를 불러온다.
from lesson16 import Person, BankAccount

'''클래스의 상속(inheritance)'''
# Student: Person이라는 클래스를 상속받아서 정의
# Student클래스는 Person클래스의 자식(sub-class) 클래스이다.
# Person클래스는 Student클래스의 부모(super class) 클래스이다.
# Student 클래스는 Person클래스의 모든 기능을 그대로 상속받는다.
class Student(Person):
    def __init__(self, name:str, age:int, gender:str, school:str):
        # Person class의 생성자를 호출한다.
        super().__init__(name, age, gender)        
        self.school = school

    # 메서드(Methon)
    # 메서드 재정의(Method Override): 부모클래스의 메서드를 자식클래스에서 재정의함
    def introduce(self):
        super().introduce() # Person클래스의 introduce()기능을 호출함
        print(f'{self.school}에 다니고 있습니다.')


if __name__ == '__main__':
    chim = Student('침착맨', 30, '남자', '한국대학교')
    chim.introduce()

    print('chim은 Student클래스의 인스턴스인가? :', isinstance(chim, Student))
    print('chim은 Person클래스의 인스턴스인가? :', isinstance(chim, Person))
    print('chim은 list클래스의 인스턴스인가? :', isinstance(chim, list))

    # object: 제일 최상위 클래스
    print('chim은 object클래스의 인스턴스인가? :', isinstance(chim, object))
    print('int는 object클래스의 인스턴스인가? :', isinstance(int(10), object))

    n1 = int(10)
    n2 = str('10')
    # n2 = int(10)
    if n1 == n2:
        print(f'{n1}과 {n2}는 같습니다')
    else:
        print(f'{n1}과 {n2}는 다릅니다')


    son1 = Person('손흥민', 30, '남자')    
    son2 = Person('손흥민', 30, '남자')
    if son1 == n1:    # son1.__eq__(son2)
        print(f'{son1}과 {chim}는 같습니다')
    else:
        print(f'{son1}과 {chim}는 다릅니다')
