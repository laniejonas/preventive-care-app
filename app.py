import streamlit as st
from rules import build_patient_profile, evaluate_preventative_rules

st.set_page_config(page_title="Preventative Care Checklist Helper")
st.title("Preventative Care Checklist Prototype")
st.write("Enter basic details below to generate a structured list of topics to discuss with a doctor.")

age = st.number_input("Age", min_value=18, max_value=120, value=67)
sex = st.selectbox("Sex", ["Female", "Male", "Other / Prefer not to say"])
conditions = st.multiselect(
    "Known medical conditions",
    ["High blood pressure", "High cholesterol", "Diabetes", "Osteoporosis"],
)
smoking_history = st.selectbox(
    "Smoking history",
    ["Never", "Former smoker", "Current smoker"],
)
concerns = st.text_area("Additional symptoms, questions, or concerns")

if st.button("Generate Checklist"):
    profile = build_patient_profile(age, sex, conditions, smoking_history, concerns)
    results = evaluate_preventative_rules(profile)

    st.subheader("Your Discussion Checklist")
    for category, items in results.items():
        st.markdown(f"### {category}")
        if items:
            for item in items:
                st.checkbox(item, key=f"{category}-{item}")
        else:
            st.caption("No starter items triggered yet for this category.")