import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------
st.set_page_config(
    page_title="NutriSmart AI",
    page_icon="🥗",
    layout="wide"
)

# ------------------------------------------------
# LUXURY PASTEL THEME
# ------------------------------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #fdfbfb, #ebedee);
}
section[data-testid="stSidebar"] {
    background: #f8f4ff;
}
h1, h2, h3 {
    color: #5e548e;
    font-weight: 600;
}
.stButton>button {
    background-color: #cdb4db;
    color: white;
    border-radius: 12px;
    height: 3em;
    border: none;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background-color: #b5838d;
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
}
[data-testid="metric-container"] {
    background-color: #fff0f6;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

st.title("🥗 NutriSmart AI")
st.markdown("### AI-Powered Personalized Nutrition Intelligence Platform")

# ------------------------------------------------
# DATA & MODEL LOADING (CACHED)
# ------------------------------------------------
@st.cache_data
def load_data():
    try:
        return pd.read_csv("calories_dataset.csv")
    except FileNotFoundError:
        # Fallback dummy data if file is missing so the app doesn't crash
        np.random.seed(42)
        return pd.DataFrame({
            "Protein (g)": np.random.uniform(5, 50, 100),
            "Carbs (g)": np.random.uniform(10, 80, 100),
            "Fat (g)": np.random.uniform(1, 30, 100),
            "Fiber (g)": np.random.uniform(0, 15, 100),
            "Sugar (g)": np.random.uniform(0, 40, 100),
            "Calories": np.random.uniform(50, 600, 100),
            "calorie_class": np.random.choice(["Low", "Medium", "High"], 100)
        })

@st.cache_resource
def train_model(df):
    le = LabelEncoder()
    df_model = df.copy()
    df_model["calorie_class_encoded"] = le.fit_transform(df_model["calorie_class"])
    
    X = df_model.drop(["calorie_class", "calorie_class_encoded"], axis=1)
    y = df_model["calorie_class_encoded"]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    acc = accuracy_score(y_test, model.predict(X_test))
    return model, le, acc, X.columns

df = load_data()
model, le, acc, feature_cols = train_model(df)

# ------------------------------------------------
# SIDEBAR NAVIGATION
# ------------------------------------------------
menu = st.sidebar.radio(
    "Navigation",
    ["🏠 Overview",
     "📊 Data Insights",
     "🤖 ML Prediction",
     "🧮 Calorie Calculator",
     "💪 Health Analyzer"]
)

# ------------------------------------------------
# OVERVIEW
# ------------------------------------------------
if menu == "🏠 Overview":
    st.subheader("Dataset Preview")
    st.dataframe(df.head(), use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Records", df.shape[0])
        st.metric("Total Features", df.shape[1])
    with col2:
        st.write("Calorie Class Distribution")
        class_counts = df["calorie_class"].value_counts().reset_index()
        class_counts.columns = ['Class', 'Count']
        fig = px.bar(class_counts, x='Class', y='Count', color='Class', 
                     color_discrete_sequence=['#cdb4db', '#ffc6ff', '#bde0fe'])
        st.plotly_chart(fig, use_container_width=True)

# ------------------------------------------------
# DATA INSIGHTS
# ------------------------------------------------
elif menu == "📊 Data Insights":
    st.subheader("Feature Distribution")
    numeric_cols = df.select_dtypes(include=np.number).columns
    feature = st.selectbox("Select Feature", numeric_cols)

    fig = px.histogram(df, x=feature, nbins=20, color_discrete_sequence=['#b5838d'])
    fig.update_layout(bargap=0.1)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Correlation Matrix")
    corr = df.corr(numeric_only=True)
    fig2 = px.imshow(corr, text_auto=".2f", color_continuous_scale="Purples", aspect="auto")
    st.plotly_chart(fig2, use_container_width=True)

# ------------------------------------------------
# ML PREDICTION
# ------------------------------------------------
elif menu == "🤖 ML Prediction":
    st.subheader("Model Performance & Explainability")
    st.success(f"Model Accuracy: {round(acc*100, 2)}%")

    importance_df = pd.DataFrame({
        "Feature": feature_cols,
        "Importance": model.feature_importances_
    }).sort_values(by="Importance", ascending=True)

    fig3 = px.bar(importance_df, x="Importance", y="Feature", orientation='h',
                  color_discrete_sequence=['#cdb4db'], title="Feature Importance")
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")
    st.subheader("Try Your Own Prediction")
    
    # Create dynamic inputs based on feature columns
    cols = st.columns(3)
    user_inputs = {}
    for i, col_name in enumerate(feature_cols):
        with cols[i % 3]:
            user_inputs[col_name] = st.number_input(f"{col_name}", value=0.0)

    if st.button("Predict Class"):
        # Predict using a DataFrame to maintain feature names and avoid warnings
        input_df = pd.DataFrame([user_inputs])
        prediction = model.predict(input_df)
        result = le.inverse_transform(prediction)
        st.success(f"Predicted Calorie Class: **{result[0]}**")

# ------------------------------------------------
# CALORIE CALCULATOR
# ------------------------------------------------
elif menu == "🧮 Calorie Calculator":
    st.subheader("Smart Calorie Estimator")
    
    protein = st.slider("Protein (g)", 0, 200, 50)
    carbs = st.slider("Carbs (g)", 0, 300, 150)
    fat = st.slider("Fat (g)", 0, 150, 60)

    calculated_calories = (protein * 4) + (carbs * 4) + (fat * 9)

    st.metric("Estimated Calories", f"{calculated_calories} kcal")
    st.info("Formula: (4 × Protein) + (4 × Carbs) + (9 × Fat)")

# ------------------------------------------------
# HEALTH ANALYZER
# ------------------------------------------------
elif menu == "💪 Health Analyzer":
    st.subheader("Personal Health Analyzer")

    col1, col2 = st.columns(2)
    with col1:
        weight = st.number_input("Weight (kg)", 30.0, 200.0, 60.0)
        height = st.number_input("Height (cm)", 100.0, 220.0, 165.0)
        age = st.number_input("Age", 10, 100, 25)
        gender = st.selectbox("Gender", ["Male", "Female"])

    with col2:
        activity = st.selectbox(
            "Activity Level",
            ["Sedentary", "Lightly Active", "Moderately Active", "Very Active"]
        )

    # BMI Logic
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        bmi_status, status_color = "Underweight", "warning"
    elif bmi < 25:
        bmi_status, status_color = "Normal", "success"
    elif bmi < 30:
        bmi_status, status_color = "Overweight", "warning"
    else:
        bmi_status, status_color = "Obese", "error"

    # BMR Logic
    if gender == "Male":
        bmr = 10*weight + 6.25*height - 5*age + 5
    else:
        bmr = 10*weight + 6.25*height - 5*age - 161

    activity_multiplier = {
        "Sedentary": 1.2, "Lightly Active": 1.375, 
        "Moderately Active": 1.55, "Very Active": 1.725
    }
    daily_calories = bmr * activity_multiplier[activity]

    # Metrics Display
    st.markdown("---")
    mcol1, mcol2 = st.columns(2)
    with mcol1:
        st.metric("Your BMI", round(bmi, 2), delta=bmi_status, delta_color="off")
    with mcol2:
        st.metric("Recommended Daily Calories", f"{round(daily_calories)} kcal")

    # Risk Insights
    if status_color == "warning":
        st.warning(f"Risk Profile ({bmi_status}): Consider adjusting your macro intake to reach a normal BMI.")
    elif status_color == "error":
        st.error(f"Risk Profile ({bmi_status}): High risk for health complications. Lifestyle modification recommended.")
    else:
        st.success("Healthy BMI range. Maintain your balanced macro intake!")

    # Macros Visualized
    st.subheader("Recommended Macro Split")
    protein_rec = daily_calories * 0.30 / 4
    carb_rec = daily_calories * 0.45 / 4
    fat_rec = daily_calories * 0.25 / 9

    pie_data = pd.DataFrame({
        "Macro": ["Protein (30%)", "Carbs (45%)", "Fat (25%)"],
        "Grams": [protein_rec, carb_rec, fat_rec]
    })
    
    fig4 = px.pie(pie_data, values='Grams', names='Macro', hole=0.4,
                  color_discrete_sequence=['#cdb4db', '#b5838d', '#ffc6ff'])
    fig4.update_traces(textinfo='value+label')
    st.plotly_chart(fig4, use_container_width=True)