# RitMentor AI 🎓

RitMentor AI is an AI-powered learning assistant designed to help students with learning, exam preparation, and academic performance prediction.

## Features

### 1. AI Chatbot
- Answers academic questions.
- Provides simple explanations.
- Maintains conversation history.

### 2. AI Notes Generator
- Generates structured study notes.
- Supports different learning levels.
- Allows notes to be downloaded.

### 3. AI Quiz Generator
- Generates multiple-choice questions.
- Provides four options per question.
- Automatically evaluates answers and displays scores.

### 4. Exam Score Prediction
- Predicts student exam scores using Machine Learning.
- Uses Linear Regression.
- Includes data preprocessing and feature engineering.
- Evaluates model performance using MAE, RMSE, and R².

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Groq API
- Joblib
- Matplotlib
- Seaborn

## Project Structure

```text
RitMentor-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── data/
│   └── StudentPerformanceFactors.csv
│
├── models/
│   └── score_prediction_model.pkl
│
└── modules/
    ├── chatbot.py
    ├── notes_generator.py
    ├── quiz_generator.py
    └── score_prediction.py
```

## Installation and Setup

1. Clone the repository.

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key
```

4. Run the application:

```bash
python -m streamlit run app.py
```

## Machine Learning Model

The Exam Score Prediction module uses Linear Regression.

Model evaluation:

- MAE: 0.4524
- RMSE: 1.8044
- R² Score: 0.7696

These results were obtained during the initial 19-feature experiment. The final model was retrained after reducing the inputs to 14 features, so its updated evaluation metrics should be reported after recalculation.

## Author

Ritika

B.Tech Computer Science and Engineering