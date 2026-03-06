// PathForge Frontend JavaScript - AI Learning Path Navigator

const API_BASE = 'http://127.0.0.1:8001';
let quizAnswers = [];

// Tab switching functionality
function showTab(tabName) {
    // Remove active class from all tabs and content
    document.querySelectorAll('.tab').forEach(tab => tab.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));

    // Add active class to selected tab and content
    document.querySelector(`button[onclick="showTab('${tabName}')"]`).classList.add('active');
    document.getElementById(tabName).classList.add('active');

    // Load specific content for certain tabs
    if (tabName === 'progress') getProgress();
}

// Profile Management
document.getElementById('profileForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const profile = {
        goal: document.getElementById('goal').value,
        level: document.getElementById('level').value,
        time_per_day: document.getElementById('time').value,
        preferred_format: document.getElementById('format').value
    };

    document.getElementById('profileResult').innerHTML = '<div class="loading">Saving profile...</div>';
    document.getElementById('profileResult').style.display = 'block';

    try {
        const response = await fetch(`${API_BASE}/set-profile`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(profile)
        });
        const result = await response.json();
        document.getElementById('profileResult').innerHTML = '<p>✅ Profile saved successfully!</p>';
    } catch (error) {
        document.getElementById('profileResult').innerHTML = '<div class="error">❌ Error saving profile. Please check if the server is running.</div>';
    }
});

// Quiz System
function startQuiz() {
    const skill = document.getElementById('skillSelect').value;
    loadQuiz(skill);
}

async function loadQuiz(skill = 'python') {
    document.getElementById('quizContainer').innerHTML = '<div class="loading">Loading quiz...</div>';
    try {
        const response = await fetch(`${API_BASE}/get-quiz?skill=${skill}`);
        const data = await response.json();
        const container = document.getElementById('quizContainer');
        container.innerHTML = '';
        quizAnswers = [];

        // Update skill description
        const descriptions = {
            'python': 'Take our comprehensive 10-question assessment to accurately determine your Python skill level. Questions cover advanced topics including comprehensions, decorators, OOP, closures, and concurrency.',
            'javascript': 'Test your JavaScript knowledge with questions covering types, closures, async programming, DOM manipulation, and modern ES6+ features.',
            'java': 'Assess your Java proficiency with questions on OOP concepts, collections, exception handling, and core Java principles.',
            'web_development': 'Evaluate your web development skills covering HTML, CSS, JavaScript, APIs, responsive design, and web security.',
            'data_science': 'Test your data science knowledge including Python libraries, statistics, machine learning algorithms, and data preprocessing.'
        };
        document.getElementById('skillDescription').textContent = descriptions[skill] || descriptions['python'];

        data.questions.forEach(q => {
            const questionDiv = document.createElement('div');
            questionDiv.className = 'quiz-question';
            questionDiv.innerHTML = `<h4>${q.question}</h4>`;

            q.options.forEach(option => {
                const optionDiv = document.createElement('div');
                optionDiv.className = 'quiz-option';
                optionDiv.textContent = option;
                optionDiv.onclick = () => selectAnswer(q.id, option, optionDiv);
                questionDiv.appendChild(optionDiv);
            });

            container.appendChild(questionDiv);
        });

        document.getElementById('submitQuiz').style.display = 'block';
    } catch (error) {
        document.getElementById('quizContainer').innerHTML = '<div class="error">Error loading quiz. Please check server connection.</div>';
    }
}

function selectAnswer(questionId, answer, element) {
    // Remove selected class from all options in this question
    element.parentNode.querySelectorAll('.quiz-option').forEach(opt => opt.classList.remove('selected'));
    element.classList.add('selected');

    // Update quiz answers array
    const existing = quizAnswers.find(a => a.question_id === questionId);
    if (existing) {
        existing.answer = answer;
    } else {
        quizAnswers.push({question_id: questionId, answer: answer});
    }
}

async function submitQuiz() {
    const skill = document.getElementById('skillSelect').value;
    const totalQuestions = skill === 'python' || skill === 'javascript' || skill === 'java' || skill === 'web_development' || skill === 'data_science' ? 10 : 10;

    if (quizAnswers.length < totalQuestions) {
        alert(`Please answer all ${totalQuestions} questions to get an accurate skill assessment`);
        return;
    }

    document.getElementById('quizResult').innerHTML = '<div class="loading">Analyzing your skills...</div>';
    document.getElementById('quizResult').style.display = 'block';

    try {
        const response = await fetch(`${API_BASE}/submit-quiz?skill=${skill}`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(quizAnswers)
        });
        const result = await response.json();

        document.getElementById('quizResult').innerHTML = `
            <h4>🎯 Skill Assessment Results</h4>
            <p><strong>Score:</strong> ${result.score.toFixed(1)}%</p>
            <p><strong>Correct Answers:</strong> ${result.correct_answers}/${result.total_questions}</p>
            <p><strong>Estimated Level:</strong> ${result.estimated_level}</p>
            <div class="progress-bar">
                <div class="progress-fill" style="width: ${result.score}%"></div>
            </div>
        `;
    } catch (error) {
        document.getElementById('quizResult').innerHTML = '<div class="error">Error submitting quiz. Please check server connection.</div>';
    }
}

// Resource Aggregator
async function getResources() {
    const skill = document.getElementById('resourceSkill').value;
    document.getElementById('resourcesResult').innerHTML = '<div class="loading">Fetching resources...</div>';
    document.getElementById('resourcesResult').style.display = 'block';

    try {
        const response = await fetch(`${API_BASE}/get-resources?skill=${skill}`);
        const data = await response.json();

        let html = '<h4>📚 Learning Resources</h4>';
        Object.keys(data.resources).forEach(category => {
            html += `<h5>${category.charAt(0).toUpperCase() + category.slice(1)}</h5>`;
            data.resources[category].forEach(resource => {
                html += `<div class="resource-item">
                    <a href="${resource.url}" target="_blank" style="color: #4ECDC4; text-decoration: none;">
                        ${resource.title}
                    </a>
                </div>`;
            });
        });

        document.getElementById('resourcesResult').innerHTML = html;
    } catch (error) {
        document.getElementById('resourcesResult').innerHTML = '<div class="error">Error loading resources. Please check server connection.</div>';
    }
}

// Learning Path Generator
document.getElementById('roadmapForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const skill = document.getElementById('rmSkill').value.trim();
    const level = document.getElementById('rmLevel').value;

    if (!skill) {
        alert('Please enter a skill to learn!');
        return;
    }

    document.getElementById('roadmapResult').innerHTML = '<div class="loading">🤖 Generating your personalized learning path...</div>';
    document.getElementById('roadmapResult').style.display = 'block';

    try {
        const response = await fetch(`${API_BASE}/generate-roadmap`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({skill: skill, level: level})
        });

        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);

        const data = await response.json();
        displayRoadmap(data);
    } catch (error) {
        document.getElementById('roadmapResult').innerHTML = '<div class="error">❌ Error generating roadmap. Please check if the server is running.</div>';
    }
});

function displayRoadmap(data) {
    let html = `<h4>🗺️ Your ${data.level} ${data.skill} Learning Path</h4>`;
    html += '<div>';
    data.roadmap.forEach((step, index) => {
        html += `<div class="roadmap-item">${index + 1}. ${step}</div>`;
    });
    html += '</div>';
    html += `<p><strong>⏰ Estimated Time:</strong> ${data.estimated_time}</p>`;
    html += `<p><strong>🤖 Generated by:</strong> ${data.generated_by === 'AI' ? 'AI (OpenAI GPT-3.5)' : 'Static Database'}</p>`;

    document.getElementById('roadmapResult').innerHTML = html;
}

// Progress Tracking
async function getProgress() {
    document.getElementById('progressResult').innerHTML = '<div class="loading">Loading progress...</div>';
    document.getElementById('progressResult').style.display = 'block';

    try {
        const response = await fetch(`${API_BASE}/get-progress`);
        const data = await response.json();

        let html = '<h4>📊 Your Progress</h4>';
        const progress = data.progress;
        const totalSteps = Object.keys(progress).length;
        const completedSteps = Object.values(progress).filter(status => status === 'completed').length;
        const progressPercent = totalSteps > 0 ? (completedSteps / totalSteps) * 100 : 0;

        html += `<div class="progress-bar">
            <div class="progress-fill" style="width: ${progressPercent}%"></div>
        </div>`;
        html += `<p>${completedSteps}/${totalSteps} steps completed (${progressPercent.toFixed(1)}%)</p>`;

        Object.keys(progress).forEach(step => {
            const status = progress[step];
            const icon = status === 'completed' ? '✅' : status === 'in_progress' ? '⏳' : '🔒';
            html += `<div class="progress-item">${icon} ${step} - ${status.replace('_', ' ')}</div>`;
        });

        document.getElementById('progressResult').innerHTML = html;
    } catch (error) {
        document.getElementById('progressResult').innerHTML = '<div class="error">Error loading progress. Please check server connection.</div>';
    }
}

async function updateProgress() {
    const step = document.getElementById('progressStep').value;
    const status = document.getElementById('progressStatus').value;

    if (!step) {
        alert('Please enter a step name');
        return;
    }

    try {
        await fetch(`${API_BASE}/update-progress`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({step: step, status: status})
        });
        getProgress(); // Refresh
        document.getElementById('progressStep').value = '';
        alert('Progress updated successfully!');
    } catch (error) {
        alert('Error updating progress. Please check server connection.');
    }
}

// Smart Recommendations
async function getRecommendations() {
    document.getElementById('recommendationsResult').innerHTML = '<div class="loading">Generating recommendations...</div>';
    document.getElementById('recommendationsResult').style.display = 'block';

    try {
        const response = await fetch(`${API_BASE}/get-recommendations`);
        const data = await response.json();

        let html = '<h4>💡 Smart Recommendations</h4>';
        if (data.recommendations.length === 0) {
            html += '<p>No specific recommendations at this time. Keep learning!</p>';
        } else {
            data.recommendations.forEach(rec => {
                html += `<div class="recommendation-item">
                    <strong>${rec.type.replace('_', ' ').toUpperCase()}</strong><br>
                    <a href="${rec.url}" target="_blank" style="color: #4ECDC4; text-decoration: none;">
                        ${rec.title}
                    </a>
                </div>`;
            });
        }

        document.getElementById('recommendationsResult').innerHTML = html;
    } catch (error) {
        document.getElementById('recommendationsResult').innerHTML = '<div class="error">Error loading recommendations. Please check server connection.</div>';
    }
}

// Initialize on page load
window.onload = async () => {
    try {
        const response = await fetch(`${API_BASE}/get-profile`);
        const data = await response.json();
        if (data.profile) {
            document.getElementById('goal').value = data.profile.goal;
            document.getElementById('level').value = data.profile.level;
            document.getElementById('time').value = data.profile.time_per_day;
            document.getElementById('format').value = data.profile.preferred_format;
        }
    } catch (error) {
        console.log('No existing profile or server not running');
    }
};