import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime

# Ключевые слова для поиска
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# URL страницы со свежими статьями
URL = 'https://habr.com/ru/articles/'

# Заголовки для имитации браузера
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

def get_articles():
    # Получаем страницу
    response = requests.get(URL, headers=HEADERS)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'lxml')
    
    # Находим все статьи на странице
    articles = soup.find_all('article')
    
    results = []
    
    for article in articles:
        # Ищем заголовок статьи
        title_elem = article.find('h2')
        if not title_elem:
            continue
        
        title = title_elem.get_text(strip=True)
        
        # Ищем ссылку на статью
        link_elem = title_elem.find('a')
        link = 'https://habr.com' + link_elem['href'] if link_elem else ''
        
        # Ищем дату публикации
        time_elem = article.find('time')
        if time_elem and time_elem.get('datetime'):
            date = time_elem['datetime'][:10]
        else:
            date = 'Дата не указана'
        
        # Получаем текст preview (краткое описание)
        preview_elem = article.find('div', class_='article-formatted-body')
        if preview_elem:
            preview_text = preview_elem.get_text(strip=True)
        else:
            preview_text = ''
        
        # Проверяем, есть ли ключевые слова в заголовке или preview
        found_keywords = []
        text_to_search = (title + ' ' + preview_text).lower()
        
        for keyword in KEYWORDS:
            if keyword.lower() in text_to_search:
                found_keywords.append(keyword)
        
        # Если нашли хотя бы одно ключевое слово - сохраняем статью
        if found_keywords:
            results.append({
                'date': date,
                'title': title,
                'link': link,
                'keywords': found_keywords
            })
    
    return results

def main():
    print(f"Поиск статей по ключевым словам: {', '.join(KEYWORDS)}")
    print("-" * 80)
    
    articles = get_articles()
    
    if articles:
        for article in articles:
            print(f"{article['date']} – {article['title']} – {article['link']}")
            print(f"  Найдены ключевые слова: {', '.join(article['keywords'])}")
            print()
    else:
        print("Статьи с указанными ключевыми словами не найдены.")

if __name__ == '__main__':
    main()
