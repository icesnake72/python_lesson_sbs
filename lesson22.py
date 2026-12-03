'''
JSON File I/O
JSON(JavaScript Object Notation) = dict. + list
이 기종간의 컴퓨터들끼리 데이터를 전송할 목적으로 고안된 데이터 전송 포맷(규약)
'''
import json     # 파이썬 기본 패키지에 포함되어 있음

def read_json_file(filename:str):
    with open(filename, 'r', encoding='utf-8') as f:
        movies = json.load(f)
        # print(type(movies))
        for movie in movies:
            print(movie['제목'])
            print(movie['출연'])
            print()

def read_score_json(filename:str):
    with open(filename, 'r', encoding='utf-8') as f:
        scores = json.load(f)
        for score in scores:
            print(score.items())

def write_json_file(filename:str, data:list|dict):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f)
            


if __name__ == '__main__':
    read_json_file('movies.json')
    scores = [
        {
            '이름':'홍길동',
            '국어':100,
            '수학':90,
            '영어':80
        },

        {
            '이름':'아이유',
            '국어':90,
            '수학':90,
            '영어':90
        },

        {
            '이름':'손흥민',
            '국어':90,
            '수학':70,
            '영어':60
        }
    ]
    write_json_file('scores.json', scores)
    read_score_json('scores.json')