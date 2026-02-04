from typing import Dict, Optional
from .resume_parser import ResumeParser
from .gorodrabot_parser import GorodRabotParser


class UniversalParser:
    """Универсальный парсер, определяющий источник резюме и использующий соответствующий парсер"""
    
    def __init__(self):
        self.hh_parser = ResumeParser()
        self.gorodrabot_parser = GorodRabotParser()
    
    def parse(self, url: str) -> Optional[Dict]:
        """
        Парсит резюме, автоматически определяя источник
        
        Args:
            url: URL резюме
            
        Returns:
            Словарь с данными резюме или None в случае ошибки
        """
        url = url.strip()
        
        print(f"🔍 Определение источника для URL: {url}")
        
        # Определяем источник по URL
        if 'hh.ru' in url:
            print("📌 Источник: hh.ru")
            return self.hh_parser.parse(url)
        
        elif 'gorodrabot.ru' in url:
            print("📌 Источник: gorodrabot.ru")
            return self.gorodrabot_parser.parse(url)
        
        else:
            print(f"❌ Неподдерживаемый источник")
            print(f"💡 Поддерживаемые сайты:")
            print(f"   - hh.ru")
            print(f"   - gorodrabot.ru")
            return None
