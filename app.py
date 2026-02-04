from flask import Flask, render_template, request, jsonify
from parser.universal_parser import UniversalParser
from analyzer.prescoring import PrescoringAnalyzer
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Инициализация компонентов
resume_parser = UniversalParser()
prescoring_analyzer = PrescoringAnalyzer(api_key=os.getenv('OPENAI_API_KEY'))


@app.route('/')
def index():
    """Главная страница приложения"""
    return render_template('index.html')


@app.route('/api/parse-resume', methods=['POST'])
def parse_resume():
    """API endpoint для парсинга резюме"""
    try:
        data = request.get_json()
        resume_url = data.get('resume_url')
        
        if not resume_url:
            return jsonify({'error': 'URL резюме не указан'}), 400
        
        # Парсинг резюме с hh.ru
        parsed_data = resume_parser.parse(resume_url)
        
        if not parsed_data:
            return jsonify({'error': 'Не удалось распарсить резюме'}), 400
        
        return jsonify({
            'success': True,
            'data': parsed_data
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/prescoring', methods=['POST'])
def prescoring():
    """API endpoint для прескоринга кандидата"""
    try:
        data = request.get_json()
        vacancy_description = data.get('vacancy_description')
        resume_url = data.get('resume_url')
        
        if not vacancy_description or not resume_url:
            return jsonify({'error': 'Необходимо указать описание вакансии и URL резюме'}), 400
        
        # Парсинг резюме
        parsed_resume = resume_parser.parse(resume_url)
        
        if not parsed_resume:
            return jsonify({'error': 'Не удалось распарсить резюме'}), 400
        
        # Прескоринг с использованием OpenAI
        result = prescoring_analyzer.analyze(vacancy_description, parsed_resume)
        
        return jsonify({
            'success': True,
            'resume_data': parsed_resume,
            'analysis': result
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
