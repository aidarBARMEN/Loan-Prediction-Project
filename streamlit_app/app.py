import streamlit as st
import requests

st.set_page_config(page_title="Loan Default Prediction | КБТУ", page_icon="🏦", layout="centered")

# === HEADER ===
st.markdown("""
<div style='text-align: center; padding-bottom: 10px;'>
    <h1 style='color:#1E40AF; margin-bottom:8px;'>🏦 Loan Default Prediction</h1>
    <h5 style='color:#475569; margin-top:0;'>Practical Introduction to Machine Learning • КБТУ</h5>
    <p style='color:#64748B; font-size:14px;'>
        <b>Студент:</b> Aitzhanov Aidar &nbsp;&nbsp;|&nbsp;&nbsp; <b>Преподаватель:</b> Issagali Konysbayev
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# === О ПРОЕКТЕ ===
with st.expander("ℹ️ О проекте и модели", expanded=False):
    st.markdown("""
    Приложение использует **ансамбль из 5 глубоких нейронных сетей (PyTorch)**, 
    обученных на реальных данных по кредитам. Модель предсказывает вероятность дефолта.
    """)

st.subheader("Введите данные заёмщика")

# === ФОРМА ===
with st.form("loan_form"):
    
    # === СЕКЦИЯ 1: Личные данные ===
    st.markdown("#### 👤 Личные данные")
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        Age = st.number_input("Возраст", 18, 100, 35)
        Education = st.selectbox("Образование", ["High School", "Bachelor's", "Master's", "PhD"])
        EmploymentType = st.selectbox("Тип занятости", ["Full-time", "Part-time", "Self-employed", "Unemployed"])
        MaritalStatus = st.selectbox("Семейное положение", ["Single", "Married", "Divorced"])
    
    with col2:
        MonthsEmployed = st.number_input("Месяцев на текущей работе", 0, 200, 66)
        HasMortgage = st.selectbox("Есть ипотека?", [0, 1], format_func=lambda x: "Да" if x else "Нет")
        HasDependents = st.selectbox("Есть иждивенцы?", [0, 1], format_func=lambda x: "Да" if x else "Нет")
        HasCoSigner = st.selectbox("Есть созаёмщик?", [0, 1], format_func=lambda x: "Да" if x else "Нет")

    st.markdown("---")

    # === СЕКЦИЯ 2: Финансовые данные ===
    st.markdown("#### 💰 Финансовые данные")
    col3, col4 = st.columns(2, gap="large")
    
    with col3:
        Income = st.number_input("Годовой доход (₸)", 15000, 300000, 87000, step=1000)
        LoanAmount = st.number_input("Сумма кредита (₸)", 5000, 400000, 250000, step=1000)
        CreditScore = st.number_input("Кредитный скоринг", 300, 850, 680)
    
    with col4:
        InterestRate = st.number_input("Процентная ставка (%)", 2.0, 35.0, 12.5, step=0.1)
        LoanTerm = st.selectbox("Срок кредита (месяцев)", [12, 24, 36, 48, 60], index=2)
        DTIRatio = st.slider("Debt-to-Income Ratio (DTI)", 0.1, 1.0, 0.45, 0.01)

    st.markdown("---")

    # === СЕКЦИЯ 3: Дополнительно ===
    st.markdown("#### 📋 Дополнительная информация")
    col5, col6 = st.columns(2, gap="large")
    
    with col5:
        NumCreditLines = st.number_input("Количество кредитных линий", 1, 15, 6)
    with col6:
        LoanPurpose = st.selectbox("Цель кредита", ["Home", "Auto", "Education", "Business", "Other"])

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Кнопка
    submitted = st.form_submit_button("🔍 Предсказать вероятность дефолта", use_container_width=True, type="primary")

# === РЕЗУЛЬТАТ ===
if submitted:
    input_data = {
        "Age": Age, "Income": Income, "LoanAmount": LoanAmount, "CreditScore": CreditScore,
        "MonthsEmployed": MonthsEmployed, "NumCreditLines": NumCreditLines,
        "InterestRate": InterestRate, "LoanTerm": LoanTerm, "DTIRatio": DTIRatio,
        "Education": Education, "EmploymentType": EmploymentType, "MaritalStatus": MaritalStatus,
        "LoanPurpose": LoanPurpose, "HasMortgage": HasMortgage,
        "HasDependents": HasDependents, "HasCoSigner": HasCoSigner
    }

    try:
        response = requests.post("http://localhost:8000/predict", json=input_data)
        if response.status_code == 200:
            result = response.json()
            
            st.success("Предсказание выполнено!")
            
            col_r1, col_r2 = st.columns(2)
            with col_r1:
                st.metric("Вероятность дефолта", f"{result['probability_of_default']*100:.2f}%")
            with col_r2:
                st.metric("Шанс одобрения", f"{result['approval_chance_percent']:.1f}%")
            
            risk = result['risk_level']
            if risk == "Низкий":
                st.success(f"**Уровень риска:** {risk}")
            elif risk == "Средний":
                st.warning(f"**Уровень риска:** {risk}")
            else:
                st.error(f"**Уровень риска:** {risk}")
            
            st.caption(f"Модель: {result.get('model', 'Advanced Ensemble (v8)')}")
        else:
            st.error(response.text)
    except Exception as e:
        st.error(f"Ошибка соединения с API: {e}")