'''
예외처리

에러의 종류:
1. 문법 에러(Syntax Error): 들여쓰기 잘못, 매개변수 순서를 다르게 줌... 등
2. 런타임 에러(Runtime Error): 실행중 발생하는 에러
3. 논리 에러(Logical Error): 결과가 의도한대로 나오지 않음
'''

# requests: 인터넷의 서버로부터 데이터를 요청하고, 요청한 데이터를 받아오는 기능을 수행한다.
import requests

# def add(n1:int=0, n2:int=0):
#     return n1 + n2

# try:
#     n = 10
#     val = input('정수를 입력하세요 >>> ')
#     val = int(val)  # 형변환시에 런타임에러가 발생할 수 있음
#     print(f'n은 10이고 입력된 값은 {val}입니다')
#     print(n + val)
# except TypeError as e:  # 데이터 타입이 매칭되지 않은경우에 발생함
#     print('값은 정수로 입력해야 합니다.')
# except ValueError as e:
#     print(f'올바른 입력인지 확인하세요: 입력값={val}')


li = [1,2,3,4,5,6,'7-',8,9,10]

tot = 0
for n in li:
    try:
        tot += n
    except TypeError as e:
        print('잘못된 데이터가 있음', n, type(n))

        # except 구문에는 안전이 보장되지 않은 코드를 삼가한다.
        # if type(n) != type(int):
        #     tot += int(n)
            

print('합계:', tot)
print('평균:', tot/len(li))


# 인터넷(네트워크 환경)을 사용하는 코드에서는 여러가지 예외상황이 발생될 수 있다.
# 따라서, try~except 구문으로 처리하는것이 요구된다.
try:
    res = requests.get('https://www.naver.com2')
    res.raise_for_status()
    print(res.text)
except requests.HTTPError as e:
    print('HttpError:', e)

except requests.ConnectionError as e:
    print('데이터를 받아올 수 없습니다:', e)

except Exception as e:
    # 위에서 대응하지 않은 에러가 발생한 경우 여기에서 처리가 됨
    print('알 수 없는 에러가 발생함:', e)


print('프로그램 정상 종료됨')
