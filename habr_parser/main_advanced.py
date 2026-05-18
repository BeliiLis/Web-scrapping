import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

# Ключевые слова для поиска
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/articles/'

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

def get_article_text(article_url):
    """Получает полный текст статьи по ссылке"""
    try:
        response = requests.get(article_url, headers=HEADERS)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'lxml')
        
        # Ищем тело статьи
        article_body = soup.find('div', class_='article-formatted-body')
        if article_body:
            return article_body.get_text(strip=True)
        return ''
    except Exception as e:
        print(f"Ошибка при получении статьи {article_url}: {e}")
        return ''

def get_articles():
    response = requests.get(URL, headers=HEADERS)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'lxml')
    articles = soup.find_all('article')
    
    results = []
    
    for article in articles:
        title_elem = article.find('h2')
        if not title_elem:
            continue
        
        title = title_elem.get_text(strip=True)
        
        link_elem = title_elem.find('a')
        full_link = 'https://habr.com' + link_elem['href'] if link_elem else ''
        
        time_elem = article.find('time')
        if time_elem and time_elem.get('datetime'):
            date = time_elem['datetime'][:10]
        else:
            date = 'Дата не указана'
        
        # Получаем полный текст статьи
        print(f"Анализируем статью: {title}...")
        full_text = get_article_text(full_link).lower()
        
        # Ищем ключевые слова в полном тексте
        found_keywords = []
        for keyword in KEYWORDS:
            if keyword.lower() in full_text:
                found_keywords.append(keyword)
        
        if found_keywords:
            results.append({
                'date': date,
                'title': title,
                'link': full_link,
                'keywords': found_keywords
            })
        
        # Небольшая задержка, чтобы не нагружать сервер
        time.sleep(0.5)
    
    return results

def main():
    print(f"Поиск статей по ключевым словам (с анализом полного текста): {', '.join(KEYWORDS)}")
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
