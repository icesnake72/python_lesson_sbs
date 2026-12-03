'''
if 문

1.
if 조건식:
    위 조건식이 참인경우 실행할 명령문(들)...

2.
if 조건식:
    위 조건식이 참인경우 실행할 명령문(들)...
else:
    위 조건식이 거짓인경우 실행할 명령문(들)...

3. 
if 조건식_1:
    조건식_1이 참인경우 실행할 명령문(들)...
elif 조건식_2:
    조건식_2이 참인경우 실행할 명령문(들)...
elif ...
elif 조건식_n:
    조건식_n이 참인경우 실행할 명령문(들)...

else:
    위 조건식들이 모두 거짓인경우 실행할 명령문(들)...
'''

# age = int(input('나이를 입력하세요 >>> '))
# if age >= 18:
#     print('당신은 성인입니다.')
#     print('당신은 편의점에서 주류를 구매할 수 있어요')

number = int(input('정수를 입력하세요 >>> '))
# if number % 2 == 0:
#     print(f'입력한 정수 {number}는(은) 짝수입니다')    
# else:
#     print(f'입력한 정수 {number}는(은) 홀수입니다')

print( '짝수' if number % 2 == 0 else '홀수' )    


# 버스요금 계산하기
# 만 65 이상은 0원
# 18 ~ 64까지는 1500원
# 13 ~ 17까지는 1000원
# 8 ~ 12까지는 500원
# 그 이하는 0원
age = int(input('나이를 입력하세요 >>> '))
if age >= 18 and age < 65:
    print('버스 요금은 1500원입니다')

elif age >= 13 and age < 18:
    print('버스 요금은 1000원입니다')

elif age >= 8 and age < 13:
    print('버스 요금은 500원입니다')

else:
    print('버스요금은 무료입니다')

num1 = int(input('첫번째 입력하세요 >>> '))
num2 = int(input('두번째 입력하세요 >>> '))
num3 = int(input('세번째 입력하세요 >>> '))
# num1, num2, num3에는 어떠한 값도 들어올 수 있습니다.
# num1, num2, num3중 가장 큰 값 한개만 출력하는 코드를 작성하세요

max = num1
if max < num2:
    max = num2

if max < num3:
    max = num3

print(max)


