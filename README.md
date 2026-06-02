🥗 NutriSmart AI
AI-Powered Personalized Nutrition Intelligence Platform
<p align="center"> <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge" /> <img src="https://img.shields.io/badge/Streamlit-Framework-ff4b4b?style=for-the-badge" /> <img src="https://img.shields.io/badge/ML-RandomForest-green?style=for-the-badge" /> <img src="https://img.shields.io/badge/HealthTech-AI-purple?style=for-the-badge" /> <img src="https://img.shields.io/badge/Status-Production--Ready-success?style=for-the-badge" /> </p>
🚀 Overview

NutriSmart AI is an AI-driven HealthTech platform that delivers:

📊 Intelligent calorie classification

🤖 Explainable machine learning insights

💪 Personalized BMI & daily calorie recommendations

🥗 Dynamic macro-nutrient guidance

📈 Interactive health analytics dashboard

This project demonstrates a full end-to-end ML pipeline combined with real-world health intelligence logic.

🎯 Problem Statement

Most nutrition tools:

❌ Provide generic calorie calculators

❌ Lack personalization

❌ Do not use machine learning

❌ Offer no explainability

NutriSmart AI solves this by integrating ML-powered insights with personalized metabolic calculations.

💡 Key Features
🤖 Machine Learning Engine

Random Forest classifier for calorie category prediction

Train-test split with performance evaluation

Feature importance visualization (Model Explainability)

📊 Data Intelligence

Dataset preview & distribution analysis

Correlation matrix visualization

Nutritional feature histograms

💪 Health Analyzer

BMI Calculation

BMR Calculation (Mifflin-St Jeor Equation)

Activity-based calorie recommendation

AI-powered health risk insights

Personalized macro split recommendation

🎨 Luxury UI

Custom pastel theme

Clean dashboard layout

Responsive metrics cards

Professional navigation structure

🧠 Tech Stack
Layer	Technology Used
Frontend UI	Streamlit
Backend ML	Scikit-learn
Data Handling	Pandas, NumPy
Visualization	Matplotlib
Algorithm	Random Forest Classifier
Health Logic	BMI + BMR Formula
🏗 System Architecture
User Input
    ↓
Streamlit UI Layer
    ↓
ML Model (Random Forest)
    ↓
Health Intelligence Engine
    ↓
Personalized Recommendation Output
📂 Project Structure
NutriSmart-AI/
│
├── app.py
├── calories_dataset.csv
├── requirements.txt
└── README.md
⚙️ Installation
git clone https://github.com/yourusername/NutriSmart-AI.git
cd NutriSmart-AI
pip install -r requirements.txt
streamlit run app.py
📊 Sample Capabilities

✔ Predict calorie class (Low / Medium / High)
✔ Analyze nutritional feature importance
✔ Calculate BMI instantly
✔ Generate personalized daily calorie target
✔ Recommend macro split based on metabolic needs

📈 Model Performance

Algorithm: Random Forest

Evaluation Metric: Accuracy

Explainability: Feature importance ranking

(Performance depends on dataset characteristics.)

🏥 Health Intelligence Logic
BMI Formula
𝐵
𝑀
𝐼
=
𝑤
𝑒
𝑖
𝑔
ℎ
𝑡
ℎ
𝑒
𝑖
𝑔
ℎ
𝑡
2
BMI=
height
2
weight
	​

BMR (Mifflin-St Jeor Equation)

For Men:

10
𝑊
+
6.25
𝐻
−
5
𝐴
+
5
10W+6.25H−5A+5

For Women:

10
𝑊
+
6.25
𝐻
−
5
𝐴
−
161
10W+6.25H−5A−161

Calorie recommendation adjusts based on activity multiplier.

🌍 Future Roadmap

🧬 User authentication & profile saving

📊 Health progress tracking dashboard

🤖 AI diet chatbot integration

📱 Mobile optimization

☁️ Cloud deployment with custom domain

📡 Integration with fitness wearables
