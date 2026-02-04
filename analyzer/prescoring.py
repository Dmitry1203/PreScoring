from openai import OpenAI
from typing import Dict, Optional
import json


class PrescoringAnalyzer:
    """Анализатор для прескоринга кандидатов с использованием OpenAI"""
    
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo"):
        """
        Инициализация анализатора
        
        Args:
            api_key: API ключ OpenAI
            model: Модель для использования (по умолчанию gpt-3.5-turbo)
        """
        self.client = OpenAI(api_key=api_key)
        self.model = model
    
    def analyze(self, vacancy_description: str, resume_data: Dict) -> Dict:
        """
        Анализирует соответствие резюме вакансии
        
        Args:
            vacancy_description: Описание вакансии
            resume_data: Распарсенные данные резюме
            
        Returns:
            Результат анализа с оценкой и рекомендациями
        """
        try:
            # Формируем промпт для OpenAI
            prompt = self._create_prompt(vacancy_description, resume_data)
            
            # Отправляем запрос к OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """Ты - опытный HR-эксперт и рекрутер с 15-летним стажем в области подбора персонала. 
Твоя задача - провести глубокий и объективный прескоринг кандидата на соответствие вакансии.

Принципы твоей работы:
1. Объективность - оценивай только факты из резюме
2. Конкретность - давай конкретные обоснования оценок
3. Баланс - видь и сильные, и слабые стороны
4. Практичность - твои рекомендации должны быть применимы на практике
5. Честность - если кандидат не подходит, прямо скажи об этом

Используй шкалу 0-10 для оценок, где:
- 0-2: Совершенно не подходит (критичные несоответствия)
- 3-4: Слабое соответствие (больше минусов чем плюсов)
- 5-6: Среднее соответствие (есть и плюсы и минусы)
- 7-8: Хорошее соответствие (больше плюсов чем минусов)
- 9-10: Идеальное соответствие (практически все требования выполнены)

Предоставь структурированный ответ в формате JSON."""
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            # Получаем результат
            result = json.loads(response.choices[0].message.content)
            
            return result
            
        except Exception as e:
            return {
                'error': f'Ошибка при анализе: {str(e)}',
                'success': False
            }
    
    def _create_prompt(self, vacancy_description: str, resume_data: Dict) -> str:
        """
        Создает промпт для OpenAI на основе вакансии и резюме
        
        Args:
            vacancy_description: Описание вакансии
            resume_data: Данные резюме
            
        Returns:
            Сформированный промпт
        """
        # Форматируем данные резюме для промпта
        resume_summary = f"""
ИНФОРМАЦИЯ О КАНДИДАТЕ:

Имя: {resume_data.get('name', 'Не указано')}
Желаемая должность: {resume_data.get('position', 'Не указано')}
Желаемая зарплата: {resume_data.get('salary', 'Не указано')}
Город: {resume_data.get('location', 'Не указано')}
Возраст: {resume_data.get('age', 'Не указано')}

ОПЫТ РАБОТЫ:
"""
        
        # Добавляем опыт работы
        for i, exp in enumerate(resume_data.get('experience', []), 1):
            resume_summary += f"\n{i}. {exp.get('position', 'Должность не указана')} в {exp.get('company', 'компании')}"
            resume_summary += f"\n   Период: {exp.get('period', 'Не указан')}"
            if exp.get('description'):
                resume_summary += f"\n   Обязанности: {exp.get('description')}"
        
        # Добавляем образование
        if resume_data.get('education'):
            resume_summary += "\n\nОБРАЗОВАНИЕ:"
            for i, edu in enumerate(resume_data.get('education', []), 1):
                resume_summary += f"\n{i}. {edu.get('institution', 'Не указано')}"
                if edu.get('faculty'):
                    resume_summary += f" - {edu.get('faculty')}"
                if edu.get('year'):
                    resume_summary += f" ({edu.get('year')})"
        
        # Добавляем навыки
        if resume_data.get('skills'):
            resume_summary += f"\n\nКЛЮЧЕВЫЕ НАВЫКИ:\n{', '.join(resume_data.get('skills', []))}"
        
        # Добавляем информацию "Обо мне"
        if resume_data.get('about'):
            resume_summary += f"\n\nО СЕБЕ:\n{resume_data.get('about')}"
        
        # Добавляем языки
        if resume_data.get('languages'):
            resume_summary += "\n\nЯЗЫКИ:"
            for lang in resume_data.get('languages', []):
                resume_summary += f"\n- {lang.get('language', 'Не указан')}"
        
        # Формируем финальный промпт
        prompt = f"""
Проанализируй соответствие кандидата требованиям вакансии и предоставь детальную оценку.

ОПИСАНИЕ ВАКАНСИИ:
{vacancy_description}

{resume_summary}

ЗАДАНИЕ:
Оцени кандидата по следующим критериям и предоставь ответ СТРОГО в формате JSON.

ВАЖНО: Используй шкалу оценки от 0 до 10, где:
- 0-2: Совершенно не подходит
- 3-4: Слабое соответствие
- 5-6: Среднее соответствие
- 7-8: Хорошее соответствие
- 9-10: Идеальное соответствие

{{
    "match_score": <число от 0 до 10 с точностью до десятых, например 7.5>,
    "match_level": "<ИДЕАЛЬНО|ОТЛИЧНО|ХОРОШО|УДОВЛЕТВОРИТЕЛЬНО|СЛАБО|НЕ ПОДХОДИТ>",
    "recommendation": "<РЕКОМЕНДУЮ|РЕКОМЕНДУЮ С ОГОВОРКАМИ|НЕ РЕКОМЕНДУЮ>",
    "summary": "<краткое резюме оценки кандидата: почему такая оценка, ключевые моменты в 3-4 предложениях>",
    "key_insights": "<главный вывод об этом кандидате одним предложением>",
    "strengths": [
        "<конкретная сильная сторона 1>",
        "<конкретная сильная сторона 2>",
        "<конкретная сильная сторона 3>"
    ],
    "weaknesses": [
        "<конкретная слабая сторона 1>",
        "<конкретная слабая сторона 2>",
        "<конкретная слабая сторона 3>"
    ],
    "detailed_scores": {{
        "skills_match": {{
            "score": <число от 0 до 10>,
            "comment": "<подробный комментарий о соответствии навыков>"
        }},
        "experience_match": {{
            "score": <число от 0 до 10>,
            "comment": "<подробный комментарий о соответствии опыта работы>"
        }},
        "education_match": {{
            "score": <число от 0 до 10>,
            "comment": "<подробный комментарий о соответствии образования>"
        }},
        "cultural_fit": {{
            "score": <число от 0 до 10>,
            "comment": "<оценка потенциального культурного соответствия>"
        }}
    }},
    "red_flags": [
        "<потенциальная проблема 1 (если есть)>",
        "<потенциальная проблема 2 (если есть)>"
    ],
    "interview_questions": [
        "<ключевой вопрос для собеседования 1>",
        "<ключевой вопрос для собеседования 2>",
        "<ключевой вопрос для собеседования 3>"
    ],
    "next_steps": "<конкретные рекомендации по дальнейшим действиям>"
}}

Будь объективным, конструктивным и конкретным в своей оценке. Обоснуй каждую оценку.
"""
        
        return prompt
