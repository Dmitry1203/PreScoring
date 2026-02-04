import requests
from bs4 import BeautifulSoup
import re
from typing import Dict, List, Optional


class ResumeParser:
    """Парсер резюме с hh.ru"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def parse(self, url: str) -> Optional[Dict]:
        """
        Парсит резюме по URL с hh.ru
        
        Args:
            url: URL резюме на hh.ru
            
        Returns:
            Словарь с данными резюме или None в случае ошибки
        """
        try:
            # Проверка, что это hh.ru
            if 'hh.ru' not in url:
                print(f"❌ Ошибка: URL должен быть с сайта hh.ru")
                raise ValueError('URL должен быть с сайта hh.ru')
            
            print(f"🔍 Парсинг резюме: {url}")
            
            # Получение страницы
            response = requests.get(url, headers=self.headers, timeout=15)
            print(f"📡 Статус ответа: {response.status_code}")
            
            if response.status_code == 404:
                print("❌ Резюме не найдено (404)")
                raise ValueError('Резюме не найдено. Проверьте URL.')
            
            if response.status_code == 403:
                print("❌ Доступ запрещен (403) - возможно резюме закрыто или требуется авторизация")
                raise ValueError('Доступ к резюме ограничен. Резюме должно быть публичным.')
            
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Проверяем, что это действительно страница резюме
            if not soup.find('body'):
                print("❌ Не удалось распарсить HTML")
                raise ValueError('Не удалось распарсить страницу')
            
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
            
            # Проверяем, что хоть что-то спарсилось
            if resume_data['name'] == 'Не указано' and resume_data['position'] == 'Не указано':
                print("⚠️ Не удалось извлечь основные данные - возможно изменилась структура сайта")
                print("💡 Попробуйте другое резюме или проверьте, что резюме публичное")
            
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
            # Вариант 1: data-qa атрибут
            name_tag = soup.find('h2', {'data-qa': 'bloko-header-1'})
            if name_tag:
                return name_tag.get_text(strip=True)
            
            # Вариант 2: Ищем в заголовках
            name_tag = soup.find('div', class_='resume-header-block')
            if name_tag:
                h1 = name_tag.find('h1')
                if h1:
                    return h1.get_text(strip=True)
            
            # Вариант 3: Любой h1 или h2 в начале страницы
            for tag in soup.find_all(['h1', 'h2'], limit=3):
                text = tag.get_text(strip=True)
                # Проверяем что это похоже на имя (содержит буквы)
                if text and len(text) > 2 and any(c.isalpha() for c in text):
                    return text
                    
        except Exception as e:
            print(f"⚠️ Ошибка извлечения имени: {e}")
        return "Не указано"
    
    def _extract_position(self, soup: BeautifulSoup) -> str:
        """Извлекает желаемую должность"""
        try:
            # Вариант 1: data-qa атрибут
            position_tag = soup.find('span', {'data-qa': 'resume-block-title-position'})
            if position_tag:
                return position_tag.get_text(strip=True)
            
            # Вариант 2: Ищем по классу
            position_tag = soup.find('div', class_='resume-block-container')
            if position_tag:
                title = position_tag.find('span', class_='resume-block__title-text')
                if title:
                    return title.get_text(strip=True)
                    
        except Exception as e:
            print(f"⚠️ Ошибка извлечения должности: {e}")
        return "Не указано"
    
    def _extract_salary(self, soup: BeautifulSoup) -> str:
        """Извлекает желаемую зарплату"""
        try:
            salary_tag = soup.find('span', {'data-qa': 'resume-block-salary'})
            if salary_tag:
                return salary_tag.get_text(strip=True)
        except:
            pass
        return "Не указано"
    
    def _extract_location(self, soup: BeautifulSoup) -> str:
        """Извлекает город проживания"""
        try:
            location_tag = soup.find('span', {'data-qa': 'resume-personal-address'})
            if location_tag:
                return location_tag.get_text(strip=True)
        except:
            pass
        return "Не указано"
    
    def _extract_age(self, soup: BeautifulSoup) -> str:
        """Извлекает возраст"""
        try:
            age_tag = soup.find('span', {'data-qa': 'resume-personal-age'})
            if age_tag:
                return age_tag.get_text(strip=True)
        except:
            pass
        return "Не указано"
    
    def _extract_experience(self, soup: BeautifulSoup) -> List[Dict]:
        """Извлекает опыт работы"""
        experience = []
        try:
            exp_section = soup.find('div', {'data-qa': 'resume-block-experience'})
            if exp_section:
                exp_items = exp_section.find_all('div', class_='resume-block-item-gap')
                
                for item in exp_items:
                    job = {}
                    
                    # Период работы
                    period = item.find('div', class_='bloko-column_xs-4')
                    if period:
                        job['period'] = period.get_text(strip=True)
                    
                    # Должность
                    position = item.find('div', {'data-qa': 'resume-block-experience-position'})
                    if position:
                        job['position'] = position.get_text(strip=True)
                    
                    # Компания
                    company = item.find('div', {'data-qa': 'resume-block-experience-company'})
                    if company:
                        job['company'] = company.get_text(strip=True)
                    
                    # Описание
                    description = item.find('div', {'data-qa': 'resume-block-experience-description'})
                    if description:
                        job['description'] = description.get_text(strip=True)
                    
                    if job:
                        experience.append(job)
        except:
            pass
        return experience
    
    def _extract_education(self, soup: BeautifulSoup) -> List[Dict]:
        """Извлекает образование"""
        education = []
        try:
            edu_section = soup.find('div', {'data-qa': 'resume-block-education'})
            if edu_section:
                edu_items = edu_section.find_all('div', class_='resume-block-item-gap')
                
                for item in edu_items:
                    edu = {}
                    
                    # Название учебного заведения
                    name = item.find('div', {'data-qa': 'resume-block-education-name'})
                    if name:
                        edu['institution'] = name.get_text(strip=True)
                    
                    # Факультет/специальность
                    faculty = item.find('div', {'data-qa': 'resume-block-education-organization'})
                    if faculty:
                        edu['faculty'] = faculty.get_text(strip=True)
                    
                    # Год окончания
                    year = item.find('div', class_='bloko-column_xs-4')
                    if year:
                        edu['year'] = year.get_text(strip=True)
                    
                    if edu:
                        education.append(edu)
        except:
            pass
        return education
    
    def _extract_skills(self, soup: BeautifulSoup) -> List[str]:
        """Извлекает ключевые навыки"""
        skills = []
        try:
            skills_section = soup.find('div', {'data-qa': 'skills-table'})
            if skills_section:
                skill_tags = skills_section.find_all('span', {'data-qa': 'bloko-tag__text'})
                skills = [skill.get_text(strip=True) for skill in skill_tags]
        except:
            pass
        return skills
    
    def _extract_about(self, soup: BeautifulSoup) -> str:
        """Извлекает информацию 'Обо мне'"""
        try:
            about_section = soup.find('div', {'data-qa': 'resume-block-skills-content'})
            if about_section:
                return about_section.get_text(strip=True)
        except:
            pass
        return ""
    
    def _extract_languages(self, soup: BeautifulSoup) -> List[Dict]:
        """Извлекает знание языков"""
        languages = []
        try:
            lang_section = soup.find('div', {'data-qa': 'resume-block-language'})
            if lang_section:
                lang_items = lang_section.find_all('p')
                for item in lang_items:
                    text = item.get_text(strip=True)
                    if text:
                        languages.append({'language': text})
        except:
            pass
        return languages
