import json, requests, os

def clear_console():
    os.system('cls')

def load_config(filename:str)->tuple[str, str, list]:
    '''
    환경파일명(filename)으로부터 JSON 내용을 읽어서 각각의 항목들을 반환한다.

    Args:
        filename: 환경파일 이름

    Returns:
        환경 파일(JSON)의 각각의 항목들을 반환한다.    
        API_KEY, BASE_URL, CATEGORIES 순으로 반환        
    '''
    with open(filename, 'r', encoding='utf-8') as f:
        cfg = json.load(f)
        return cfg['API_KEY'], cfg['BASE_URL'], cfg['CATEGORIES']        

def select_category(categories:list) -> str:
    '''
    카테고리 목록(list)을 받아서 순번을 주어 출력하고 선택된 카테고리명을 반환해준다.
    Args:
        categories: 카테고리 목록을 list형식으로 받음

    Returns:
        사용자가 선택한 카테고리명
    '''
    clear_console() # 화면 클리어

    for i, cat in enumerate(categories):
        print(f'{i+1}: {cat}')

    print('-'*30)
    try:
        sel = int(input('카테고리 번호를 선택하세요 >>> '))
        print('-'*30)
    except ValueError:
        print('카테고리 번호를 잘 못 입력했습니다.')
        return None

    return categories[sel-1]


def make_url(base_url:str, category:str, api_key:str, country:str='us')->str:
    return f'{base_url}?country={country}&category={category}&apiKey={api_key}'


def request_news(url:str) -> list:
    '''
    url을 입력으로 받아서 뉴스 기사 목록을 반환한다.
    Args:
        url: 요청할 news api url

    Returns:
        반환받은 기사들의 목록
    '''
    res = requests.get(url) # url을 이용하여 요청을 보내고 응답을 받는다.
    res.raise_for_status()  # 호출에 문제가 있으면 에러를 발생시킴
    # print(res.text)         # 응답받은 내용을 그대로 출력    
    result = res.json()
    # print('호출결과:', result['status'])
    if result['status'] != 'ok':
        raise RuntimeError('NEWS API 호출 실패!!!')

    return result['articles']


def display_articles(articles:list, category:str):
    clear_console()
    print('카테고리:', category)
    print('-'*40)
    for article in articles:
        print('제목:', article['title'])
        print('저자:', article['author'])    # 저자:        
        print('발행처:', article['source']['name'])    # 발행처
        print('발행일:', article['publishedAt'])    # 발행일:
        print('원본기사:', article['url'])    # 원본기사: url
        print()



if __name__ == '__main__':
    api_key, base_url, categories = load_config('news_config.json')
    cat = select_category(categories)
    url = make_url(base_url, cat, api_key)
    articles = request_news(url)
    display_articles(articles, cat)

    