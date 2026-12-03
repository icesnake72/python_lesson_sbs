'''
함수(Function)

키워드 매개변수(Key-word Arguments): 딕셔너리를 매개변수로 활용
'''

def sum(*values):
    tot = 0
    for n in values:
        tot += n

    return tot


def print_dict(**kwargs):   # {'name': '손흥민', 'team': 'LA', 'number': 7}
    print(kwargs)
    print(type(kwargs))
    print('이름:', kwargs['name'])


sum(1,2,3,4,5)
# di = {'name':'홍길동', 'age':20}
print_dict(name='홍길동', age=20)
print_dict(name='손흥민', team='LA', number=7)
# print_dict(job='가수', country='대한민국')





