import requests
from bs4 import BeautifulSoup

class SimpleParagraphParser:
    def get_paragraphs(self, url):  # Маскируемся под обычный браузер, чтобы сайт не заблокировал нашего робота
        headers = {"User-Agent": "Mozilla/5.0"}
         # Блок "попробуй сделать это" (на случай, если пропадет интернет или сайт упадет)
        try:
            # Делаем запрос с таймаутом 10 секунд
            response = requests.get(url, headers=headers, timeout=10)
            
            # Парсим HTML и собираем текст из тегов <p> без пустых строк
            soup = BeautifulSoup(response.text, 'html.parser')
            return [p.get_text().strip() for p in soup.find_all('p') if p.get_text().strip()]
            
        except Exception as e: # Выводим на экран сообщение о проблеме
            print(f"Ошибка: {e}")
            return []

# Проверочный скрипт
if __name__ == "__main__": 
    # Создаем экземпляр нашего парсера
    parser = SimpleParagraphParser() 
    url = "https://top-academy.ru" 
 
    paragraphs = parser.get_paragraphs(url) 
 
    if paragraphs: 
        print("Первые 5 параграфов:") 
        for i, p in enumerate(paragraphs[:5], 1): 
            # Если строчка длиннее 100 символов — обрезаем её и ставим три точки, если короткая — выводим целиком
            print(f"{i}. {p[:100]}..." if len(p) > 100 else f"{i}. {p}") 
    else:     # Если список пустой
        print("Не удалось получить параграфы со страницы")
