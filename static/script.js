document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('prescoringForm');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const parseOnlyBtn = document.getElementById('parseOnlyBtn');
    const resultsDiv = document.getElementById('results');
    const errorDiv = document.getElementById('error');
    const candidateInfoDiv = document.getElementById('candidateInfo');
    const scoringResultsDiv = document.getElementById('scoringResults');

    // Обработчик полного анализа
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        await performAnalysis(true);
    });

    // Обработчик только парсинга
    parseOnlyBtn.addEventListener('click', async function() {
        await performAnalysis(false);
    });

    async function performAnalysis(fullAnalysis = true) {
        const vacancyDescription = document.getElementById('vacancyDescription').value;
        const resumeUrl = document.getElementById('resumeUrl').value;

        // Валидация
        if (!resumeUrl) {
            showError('Пожалуйста, укажите ссылку на резюме');
            return;
        }

        if (fullAnalysis && !vacancyDescription) {
            showError('Пожалуйста, укажите описание вакансии');
            return;
        }

        // Показываем загрузку
        setLoading(true);
        hideError();
        hideResults();

        try {
            let result;

            if (fullAnalysis) {
                // Полный анализ
                result = await fetch('/api/prescoring', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        vacancy_description: vacancyDescription,
                        resume_url: resumeUrl
                    })
                });
            } else {
                // Только парсинг
                result = await fetch('/api/parse-resume', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        resume_url: resumeUrl
                    })
                });
            }

            const data = await result.json();

            if (!result.ok || data.error) {
                throw new Error(data.error || 'Произошла ошибка при анализе');
            }

            // Отображаем результаты
            if (fullAnalysis) {
                displayFullResults(data.resume_data, data.analysis);
            } else {
                displayResumeOnly(data.data);
            }

        } catch (error) {
            showError(error.message);
        } finally {
            setLoading(false);
        }
    }

    function displayFullResults(resumeData, analysis) {
        // Отображаем информацию о кандидате
        displayCandidateInfo(resumeData);

        // Отображаем результаты анализа
        displayScoringResults(analysis);

        resultsDiv.style.display = 'block';
        scoringResultsDiv.style.display = 'block';
    }

    function displayResumeOnly(resumeData) {
        // Отображаем только информацию о кандидате
        displayCandidateInfo(resumeData);

        resultsDiv.style.display = 'block';
        scoringResultsDiv.style.display = 'none';
    }

    function displayCandidateInfo(data) {
        let html = '<div class="info-grid">';

        html += createInfoItem('Имя', data.name);
        html += createInfoItem('Желаемая должность', data.position);
        html += createInfoItem('Зарплата', data.salary);
        html += createInfoItem('Город', data.location);
        html += createInfoItem('Возраст', data.age);

        html += '</div>';

        // Опыт работы
        if (data.experience && data.experience.length > 0) {
            html += '<h4 style="margin-top: 20px; margin-bottom: 12px;">Опыт работы</h4>';
            data.experience.forEach(exp => {
                html += `
                    <div class="experience-item">
                        <h5>${exp.position || 'Должность не указана'}</h5>
                        <div class="experience-period">${exp.company || ''} • ${exp.period || ''}</div>
                        ${exp.description ? `<p style="margin-top: 8px; color: var(--text-secondary);">${exp.description}</p>` : ''}
                    </div>
                `;
            });
        }

        // Образование
        if (data.education && data.education.length > 0) {
            html += '<h4 style="margin-top: 20px; margin-bottom: 12px;">🎓 Образование</h4>';
            data.education.forEach(edu => {
                html += `
                    <div class="education-item">
                        <h5>${edu.institution || 'Не указано'}</h5>
                        ${edu.faculty ? `<div>${edu.faculty}</div>` : ''}
                        ${edu.year ? `<div class="education-year">${edu.year}</div>` : ''}
                    </div>
                `;
            });
        }

        // Навыки
        if (data.skills && data.skills.length > 0) {
            html += '<h4 style="margin-top: 20px; margin-bottom: 12px;">Ключевые навыки</h4>';
            html += '<div class="skills-container">';
            data.skills.forEach(skill => {
                html += `<span class="skill-tag">${skill}</span>`;
            });
            html += '</div>';
        }

        // О себе
        if (data.about) {
            html += '<h4 style="margin-top: 20px; margin-bottom: 12px;">О себе</h4>';
            html += `<p style="padding: 16px; background: white; border-radius: 6px;">${data.about}</p>`;
        }

        document.getElementById('candidateDetails').innerHTML = html;
    }

    function displayScoringResults(analysis) {
        let html = '';

        // Общая оценка с новой шкалой 0-10
        const score = analysis.match_score || 0;
        const matchLevel = analysis.match_level || 'НЕ ОПРЕДЕЛЕНО';
        const scoreClass = score >= 7 ? 'score-high' : score >= 5 ? 'score-medium' : 'score-low';

        html += `
            <div class="score-container">
                <div class="score-circle ${scoreClass}">
                    ${score}<span style="font-size: 2rem;">/10</span>
                </div>
                <h4>Оценка соответствия</h4>
                <div class="match-level">${matchLevel}</div>
                ${createRecommendationBadge(analysis.recommendation)}
            </div>
        `;

        // Ключевой вывод
        if (analysis.key_insights) {
            html += `
                <div style="padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 8px; margin-bottom: 20px; box-shadow: var(--shadow-lg);">
                    <strong style="font-size: 1.1rem;">Ключевой вывод:</strong>
                    <p style="margin-top: 10px; font-size: 1.05rem; line-height: 1.6;">${analysis.key_insights}</p>
                </div>
            `;
        }

        // Краткое резюме
        if (analysis.summary) {
            html += `
                <div style="padding: 16px; background: white; border-radius: 6px; margin-bottom: 20px; border-left: 4px solid var(--primary-color);">
                    <strong>Резюме анализа:</strong>
                    <p style="margin-top: 8px; color: var(--text-secondary); line-height: 1.6;">${analysis.summary}</p>
                </div>
            `;
        }

        // Сильные стороны
        if (analysis.strengths && analysis.strengths.length > 0) {
            html += '<div class="list-section"><h4>Сильные стороны</h4>';
            html += '<ul class="strengths-list">';
            analysis.strengths.forEach(strength => {
                html += `<li>${strength}</li>`;
            });
            html += '</ul></div>';
        }

        // Слабые стороны
        if (analysis.weaknesses && analysis.weaknesses.length > 0) {
            html += '<div class="list-section"><h4>Слабые стороны</h4>';
            html += '<ul class="weaknesses-list">';
            analysis.weaknesses.forEach(weakness => {
                html += `<li>${weakness}</li>`;
            });
            html += '</ul></div>';
        }

        // Детальные оценки
        if (analysis.detailed_scores) {
            html += '<h4 style="margin-top: 24px; margin-bottom: 12px;">Детальная оценка по критериям</h4>';
            html += '<div class="analysis-grid">';

            const details = analysis.detailed_scores;

            if (details.skills_match) {
                html += createAnalysisItem('Соответствие навыков', details.skills_match.score, details.skills_match.comment);
            }

            if (details.experience_match) {
                html += createAnalysisItem('Соответствие опыта', details.experience_match.score, details.experience_match.comment);
            }

            if (details.education_match) {
                html += createAnalysisItem('Соответствие образования', details.education_match.score, details.education_match.comment);
            }

            if (details.cultural_fit) {
                html += createAnalysisItem('Культурное соответствие', details.cultural_fit.score, details.cultural_fit.comment);
            }

            html += '</div>';
        }

        // Красные флаги
        if (analysis.red_flags && analysis.red_flags.length > 0 && analysis.red_flags[0]) {
            html += '<div class="list-section" style="margin-top: 20px;">';
            html += '<h4>🚩 Потенциальные проблемы</h4>';
            html += '<ul class="red-flags-list">';
            analysis.red_flags.forEach(flag => {
                if (flag) html += `<li>${flag}</li>`;
            });
            html += '</ul></div>';
        }

        // Вопросы для собеседования
        if (analysis.interview_questions && analysis.interview_questions.length > 0) {
            html += '<div class="list-section" style="margin-top: 20px;">';
            html += '<h4>Рекомендуемые вопросы для собеседования</h4>';
            html += '<ul class="interview-questions-list">';
            analysis.interview_questions.forEach(question => {
                html += `<li>${question}</li>`;
            });
            html += '</ul></div>';
        }

        // Следующие шаги
        if (analysis.next_steps) {
            html += `
                <div style="margin-top: 24px; padding: 16px; background: #eff6ff; border-left: 4px solid var(--primary-color); border-radius: 6px;">
                    <strong>Рекомендации:</strong>
                    <p style="margin-top: 8px;">${analysis.next_steps}</p>
                </div>
            `;
        }

        document.getElementById('scoringDetails').innerHTML = html;
    }

    function createInfoItem(label, value) {
        return `
            <div class="info-item">
                <div class="info-label">${label}</div>
                <div class="info-value">${value || 'Не указано'}</div>
            </div>
        `;
    }

    function createRecommendationBadge(recommendation) {
        let badgeClass = 'additional';
        let badgeText = recommendation || 'Требуется оценка';

        if (recommendation === 'РЕКОМЕНДУЮ') {
            badgeClass = 'recommend';
        } else if (recommendation === 'НЕ РЕКОМЕНДУЮ') {
            badgeClass = 'not-recommend';
        } else if (recommendation === 'РЕКОМЕНДУЮ С ОГОВОРКАМИ') {
            badgeClass = 'additional';
        }

        return `<div class="recommendation ${badgeClass}">${badgeText}</div>`;
    }

    function createAnalysisItem(title, score, comment) {
        const percentage = (score / 10) * 100;
        const scoreClass = score >= 7 ? '#10b981' : score >= 5 ? '#f59e0b' : '#ef4444';
        
        return `
            <div class="analysis-item">
                <h5>${title}</h5>
                <div style="display: flex; align-items: center; gap: 12px; margin-top: 8px;">
                    <div class="progress-bar" style="flex: 1;">
                        <div class="progress-fill" style="width: ${percentage}%; background: ${scoreClass};"></div>
                    </div>
                    <strong style="min-width: 50px; text-align: right; color: ${scoreClass};">${score}/10</strong>
                </div>
                <p style="margin-top: 8px; color: var(--text-secondary); font-size: 0.9rem; line-height: 1.5;">${comment}</p>
            </div>
        `;
    }

    function setLoading(isLoading) {
        const btnText = analyzeBtn.querySelector('.btn-text');
        const loader = analyzeBtn.querySelector('.loader');

        if (isLoading) {
            btnText.textContent = 'Анализирую...';
            loader.style.display = 'inline-block';
            analyzeBtn.disabled = true;
            parseOnlyBtn.disabled = true;
        } else {
            btnText.textContent = 'Анализировать кандидата';
            loader.style.display = 'none';
            analyzeBtn.disabled = false;
            parseOnlyBtn.disabled = false;
        }
    }

    function showError(message) {
        errorDiv.textContent = 'Ошибка: ' + message;
        errorDiv.style.display = 'block';
    }

    function hideError() {
        errorDiv.style.display = 'none';
    }

    function hideResults() {
        resultsDiv.style.display = 'none';
    }
});
