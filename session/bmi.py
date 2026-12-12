import streamlit as st

st.set_page_config(page_title="BMI Calculator", page_icon="⚖️")

st.title("⚖️ BMI Calculator")
st.write("Calculate your Body Mass Index")

st.divider()

# User inputs
st.subheader("Enter Your Details")

weight = st.number_input(
    "Weight (kg)",
    min_value=1.0,
    max_value=300.0,
    value=50.0
)

height = st.number_input(
    "Height (cm)",
    min_value=50.0,
    max_value=250.0,
    value=160.0
)

# Calculate BMI
if st.button("Calculate BMI"):

    height_m = height / 100

    bmi = weight / (height_m ** 2)

    st.success("BMI Calculation Completed!")

    st.metric("Your BMI", round(bmi, 2))

    st.info(
        "BMI is a screening measurement, not a complete measure of health."
    )

st.divider()

st.write("Created using Python and Streamlit ❤️")