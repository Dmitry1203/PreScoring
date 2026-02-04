import requests
from bs4 import BeautifulSoup
import re
from typing import Dict, List, Optional


class GorodRabotParser:
    """Парсер резюме с gorodrabot.ru"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    
    def parse(self, url: str) -> Optional[Dict]:
        """
        Парсит резюме по URL с gorodrabot.ru
        
        Args:
            url: URL резюме на gorodrabot.ru
            
        Returns:
            Словарь с данными резюме или None в случае ошибки
        """
        try:
            print(f"🔍 Парсинг резюме с gorodrabot.ru: {url}")
            
            # Получение страницы
            response = requests.get(url, headers=self.headers, timeout=15)
            print(f"📡 Статус ответа: {response.status_code}")
            
            if response.status_code == 404:
                print("❌ Резюме не найдено (404)")
                raise ValueError('Резюме не найдено. Проверьте URL.')
            
            if response.status_code == 403:
                print("❌ Доступ запрещен (403)")
                raise ValueError('Доступ к резюме ограничен.')
            
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            print("✅ HTML успешно загружен")
            
            # Извлечение данных
            resume_data = {
                'name': self._extract_name(soup),
                'position': self._extract_position(soup),
                'salary': self._extract_salary(soup),
                'location': self._extract_location(soup),
                'age': self._extract_age(soup),
                'experience': self._extract_experience(soup),
                'education': self._extract_education(soup),
                'skills': self._extract_skills(soup),
                'about': self._extract_about(soup),
                'languages': self._extract_languages(soup),
                'url': url
            }
            
            print("✅ Парсинг завершен успешно")
            return resume_data
            
        except requests.exceptions.Timeout:
            print(f"❌ Превышено время ожидания при загрузке резюме")
            return None
        except requests.exceptions.ConnectionError:
            print(f"❌ Ошибка соединения. Проверьте интернет-подключение")
            return None
        except Exception as e:
            print(f"❌ Ошибка при парсинге резюме: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
    
    def _extract_name(self, soup: BeautifulSoup) -> str:
        """Извлекает имя кандидата"""
        try:
            # Вариант 1: Ищем h1 с именем
            name_tag = soup.find('h1', class_='resume-title')
            if name_tag:
                return name_tag.get_text(strip=True)
            
            # Вариант 2: Любой h1
            name_tag = soup.find('h1')
            if name_tag:
                text = name_tag.get_text(strip=True)
                if text and len(text) > 2:
                    return text
            
            # Вариант 3: meta теги
            meta_title = soup.find('meta', property='og:title')
            if meta_title and meta_title.get('content'):
                return meta_title['content'].split('-')[0].strip()
                
        except Exception as e:
            print(f"⚠️ Ошибка извлечения имени: {e}")
        return "Не указано"
    
    def _extract_position(self, soup: BeautifulSoup) -> str:
        """Извлекает желаемую должность"""
        try:
            # Вариант 1: Класс с должностью
            position_tag = soup.find('div', class_='resume-position')
            if position_tag:
                return position_tag.get_text(strip=True)
            
            # Вариант 2: В подзаголовке
            subtitle = soup.find('p', class_='resume-subtitle')
            if subtitle:
                return subtitle.get_text(strip=True)
            
            # Вариант 3: Ищем после h1
            h1 = soup.find('h1')
            if h1 and h1.find_next('div'):
                next_div = h1.find_next('div')
                text = next_div.get_text(strip=True)
                if text and len(text) < 100:  # Должность не должна быть слишком длинной
                    return text
                    
        except Exception as e:
            print(f"⚠️ Ошибка извлечения должности: {e}")
        return "Не указано"
    
    def _extract_salary(self, soup: BeautifulSoup) -> str:
        """Извлекает желаемую зарплату"""
        try:
            # Ищем по ключевым словам
            for text in soup.find_all(text=re.compile(r'зарплат|salary|оплата', re.I)):
                parent = text.parent
                if parent:
                    salary_text = parent.get_text(strip=True)
                    # Ищем числа
                    numbers = re.findall(r'\d+[\s\d]*', salary_text)
                    if numbers:
                        return salary_text
                        
        except Exception as e:
            print(f"⚠️ Ошибка извлечения зарплаты: {e}")
        return "Не указано"
    
    def _extract_location(self, soup: BeautifulSoup) -> str:
        """Извлекает город проживания"""
        try:
            # Вариант 1: Ищем иконку локации или адрес
            location = soup.find('span', class_=re.compile(r'location|address|city'))
            if location:
                return location.get_text(strip=True)
            
            # Вариант 2: Ищем по тексту
            for text in soup.find_all(text=re.compile(r'Город|Регион|Location', re.I)):
                parent = text.parent
                if parent and parent.find_next():
                    location_text = parent.find_next().get_text(strip=True)
                    if location_text and len(location_text) < 50:
                        return location_text
                        
        except Exception as e:
            print(f"⚠️ Ошибка извлечения города: {e}")
        return "Не указано"
    
    def _extract_age(self, soup: BeautifulSoup) -> str:
        """Извлекает возраст"""
        try:
            # Ищем возраст по паттерну
            age_pattern = re.compile(r'(\d{2})\s*(год|лет|years)', re.I)
            for text in soup.find_all(string=age_pattern):
                match = age_pattern.search(text)
                if match:
                    return match.group(0)
                    
        except Exception as e:
            print(f"⚠️ Ошибка извлечения возраста: {e}")
        return "Не указано"
    
    def _extract_experience(self, soup: BeautifulSoup) -> List[Dict]:
        """Извлекает опыт работы"""
        experience = []
        try:
            # Ищем секцию с опытом
            exp_section = soup.find(['div', 'section'], class_=re.compile(r'experience|work-history', re.I))
            
            if not exp_section:
                # Альтернативный поиск по заголовкам
                for heading in soup.find_all(['h2', 'h3'], string=re.compile(r'Опыт работы|Experience', re.I)):
                    exp_section = heading.find_next(['div', 'section'])
                    if exp_section:
                        break
            
            if exp_section:
                # Ищем элементы опыта
                items = exp_section.find_all(['div', 'li'], class_=re.compile(r'experience-item|job|work-item'))
                
                if not items:
                    # Пробуем найти все div внутри секции
                    items = exp_section.find_all('div', recursive=False)
                
                for item in items[:10]:  # Ограничиваем 10 записями
                    job = {}
                    text = item.get_text(strip=True)
                    
                    if len(text) > 10:  # Минимальная длина для валидной записи
                        # Пытаемся извлечь структурированные данные
                        job['description'] = text[:500]  # Ограничиваем длину
                        
                        # Ищем даты
                        dates = re.findall(r'\d{4}', text)
                        if dates:
                            job['period'] = ' - '.join(dates[:2])
                        
                        experience.append(job)
                        
        except Exception as e:
            print(f"⚠️ Ошибка извлечения опыта: {e}")
        return experience
    
    def _extract_education(self, soup: BeautifulSoup) -> List[Dict]:
        """Извлекает образование"""
        education = []
        try:
            # Ищем секцию с образованием
            edu_section = soup.find(['div', 'section'], class_=re.compile(r'education', re.I))
            
            if not edu_section:
                # Альтернативный поиск по заголовкам
                for heading in soup.find_all(['h2', 'h3'], string=re.compile(r'Образование|Education', re.I)):
                    edu_section = heading.find_next(['div', 'section'])
                    if edu_section:
                        break
            
            if edu_section:
                items = edu_section.find_all(['div', 'li'], class_=re.compile(r'education-item'))
                
                if not items:
                    items = edu_section.find_all('div', recursive=False)
                
                for item in items[:5]:  # Ограничиваем 5 записями
                    edu = {}
                    text = item.get_text(strip=True)
                    
                    if len(text) > 10:
                        edu['institution'] = text[:200]
                        
                        # Ищем год
                        years = re.findall(r'\d{4}', text)
                        if years:
                            edu['year'] = years[0]
                        
                        education.append(edu)
                        
        except Exception as e:
            print(f"⚠️ Ошибка извлечения образования: {e}")
        return education
    
    def _extract_skills(self, soup: BeautifulSoup) -> List[str]:
        """Извлекает ключевые навыки"""
        skills = []
        try:
            # Ищем секцию с навыками
            skills_section = soup.find(['div', 'section'], class_=re.compile(r'skills|competencies', re.I))
            
            if not skills_section:
                for heading in soup.find_all(['h2', 'h3'], string=re.compile(r'Навыки|Skills|Ключевые навыки', re.I)):
                    skills_section = heading.find_next(['div', 'section', 'ul'])
                    if skills_section:
                        break
            
            if skills_section:
                # Ищем теги или список
                skill_tags = skills_section.find_all(['span', 'li', 'a'], class_=re.compile(r'skill|tag'))
                
                if skill_tags:
                    skills = [tag.get_text(strip=True) for tag in skill_tags if tag.get_text(strip=True)]
                else:
                    # Пробуем разбить текст по запятым
                    text = skills_section.get_text(strip=True)
                    skills = [s.strip() for s in text.split(',') if s.strip() and len(s.strip()) < 50]
                    
        except Exception as e:
            print(f"⚠️ Ошибка извлечения навыков: {e}")
        return skills[:20]  # Ограничиваем 20 навыками
    
    def _extract_about(self, soup: BeautifulSoup) -> str:
        """Извлекает информацию 'Обо мне'"""
        try:
            # Ищем секцию "Обо мне"
            for heading in soup.find_all(['h2', 'h3'], string=re.compile(r'О себе|About|Обо мне', re.I)):
                about_section = heading.find_next(['div', 'p', 'section'])
                if about_section:
                    text = about_section.get_text(strip=True)
                    if len(text) > 20:
                        return text[:1000]  # Ограничиваем длину
                        
        except Exception as e:
            print(f"⚠️ Ошибка извлечения 'О себе': {e}")
        return ""
    
    def _extract_languages(self, soup: BeautifulSoup) -> List[Dict]:
        """Извлекает знание языков"""
        languages = []
        try:
            # Ищем секцию с языками
            for heading in soup.find_all(['h2', 'h3'], string=re.compile(r'Языки|Languages', re.I)):
                lang_section = heading.find_next(['div', 'ul', 'section'])
                if lang_section:
                    lang_items = lang_section.find_all(['li', 'p', 'div'])
                    for item in lang_items[:5]:
                        text = item.get_text(strip=True)
                        if text and len(text) < 100:
                            languages.append({'language': text})
                    break
                    
        except Exception as e:
            print(f"⚠️ Ошибка извлечения языков: {e}")
        return languages
