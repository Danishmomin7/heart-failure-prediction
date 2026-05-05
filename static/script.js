document.getElementById('predictionForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const btn = document.querySelector('.btn-predict');
    btn.disabled = true;
    btn.textContent = 'Predicting...';

    try {
        const formData = {
            age: document.getElementById('age').value,
            sex: document.getElementById('sex').value,
            chest_pain_type: document.getElementById('chest_pain_type').value,
            resting_bp: document.getElementById('resting_bp').value,
            cholesterol: document.getElementById('cholesterol').value,
            fasting_bs: document.getElementById('fasting_bs').value,
            resting_ecg: document.getElementById('resting_ecg').value,
            max_hr: document.getElementById('max_hr').value,
            exercise_angina: document.getElementById('exercise_angina').value,
            oldpeak: document.getElementById('oldpeak').value,
            st_slope: document.getElementById('st_slope').value
        };

        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        const data = await response.json();

        if (!response.ok) {
            showError(data.error || 'An error occurred during prediction');
        } else {
            showResult(data);
        }
    } catch (error) {
        showError('Network error: ' + error.message);
    } finally {
        btn.disabled = false;
        btn.textContent = 'Predict';
    }
});

function showResult(data) {
    const resultSection = document.getElementById('resultSection');
    const errorSection = document.getElementById('errorSection');
    
    errorSection.style.display = 'none';

    const riskStatus = data.risk;
    const probability = data.probability;
    
    document.getElementById('riskStatus').textContent = riskStatus;
    document.getElementById('probability').textContent = probability + '%';

    const resultCard = document.getElementById('resultCard');
    if (data.prediction === 1) {
        resultCard.style.borderLeftColor = '#f44336';
        resultCard.style.backgroundColor = '#ffebee';
    } else {
        resultCard.style.borderLeftColor = '#4caf50';
        resultCard.style.backgroundColor = '#e8f5e9';
    }

    resultSection.style.display = 'block';
    resultSection.scrollIntoView({ behavior: 'smooth' });
}

function showError(message) {
    const errorSection = document.getElementById('errorSection');
    const resultSection = document.getElementById('resultSection');
    
    resultSection.style.display = 'none';
    
    document.getElementById('errorMessage').textContent = 'Error: ' + message;
    errorSection.style.display = 'block';
    errorSection.scrollIntoView({ behavior: 'smooth' });
}
