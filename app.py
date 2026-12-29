
import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="College Placement Predictor",
    page_icon="🎓",
    layout="wide"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("models/placement_prediction_model.pkl")

if not os.path.exists("models/placement_prediction_model.pkl"):
    st.error("Model file not found. Save your trained model first.")
    st.stop()

model = load_model()

st.title("College Placement Prediction System")
st.write("Predict student placement outcomes using Machine Learning.")

st.info("Enter the student's details below.")

with st.form("student_form"):

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Academic Details")

        ssc_p = st.number_input("SSC Percentage", 0.0, 100.0, 60.0)
        ssc_b = st.selectbox("SSC Board", ["Central", "Others"])

        hsc_p = st.number_input("HSC Percentage", 0.0, 100.0, 60.0)
        hsc_b = st.selectbox("HSC Board", ["Central", "Others"])

        hsc_s = st.selectbox(
            "HSC Stream",
            ["Commerce", "Science", "Arts"]
        )

        degree_p = st.number_input("Degree Percentage", 0.0, 100.0, 60.0)

    with col2:
        st.subheader("Other Details")

        degree_t = st.selectbox(
            "Degree Type",
            ["Sci&Tech", "Comm&Mgmt", "Others"]
        )

        workex = st.selectbox("Work Experience", ["No", "Yes"])

        etest_p = st.number_input(
            "Employability Test Percentage", 0.0, 100.0, 60.0
        )

        specialisation = st.selectbox(
            "MBA Specialisation", ["Mkt&Fin", "Mkt&HR"]
        )

        mba_p = st.number_input("MBA Percentage", 0.0, 100.0, 60.0)

    submit = st.form_submit_button("Predict Placement")

if submit:

    student = pd.DataFrame([{
        "ssc_p": ssc_p,
        "ssc_b": ssc_b,
        "hsc_p": hsc_p,
        "hsc_b": hsc_b,
        "hsc_s": hsc_s,
        "degree_p": degree_p,
        "degree_t": degree_t,
        "workex": workex,
        "etest_p": etest_p,
        "specialisation": specialisation,
        "mba_p": mba_p
    }])

    prediction = model.predict(student)[0]
    probabilities = model.predict_proba(student)[0]
    classes = list(model.classes_)

    placed_probability = probabilities[classes.index("Placed")]
    not_placed_probability = probabilities[classes.index("Not Placed")]

    st.subheader("Prediction Result")

    if prediction == "Placed":
        st.success("Student is likely to be Placed")
    else:
        st.warning("Student is likely to be Not Placed")

    col1, col2 = st.columns(2)

    col1.metric("Placed Probability", f"{placed_probability * 100:.2f}%")
    col2.metric("Not Placed Probability", f"{not_placed_probability * 100:.2f}%")

    st.subheader("Prediction Probability")

    chart_data = pd.DataFrame({
        "Outcome": ["Placed", "Not Placed"],
        "Probability": [placed_probability, not_placed_probability]
    })

    st.bar_chart(chart_data.set_index("Outcome"))

    with st.expander("View Student Details"):
        st.dataframe(student)
