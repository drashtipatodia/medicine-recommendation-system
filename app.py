import streamlit as st
import pickle
import pandas as pd

# -----------------------------
# Load Files
# -----------------------------
model = pickle.load(open("model.pkl", "rb"))
symptoms_list = pickle.load(open("symptoms.pkl", "rb"))

medicine_df = pd.read_csv("medicine.csv")
medicine_df.columns = medicine_df.columns.str.strip().str.lower()

# -----------------------------
# Functions
# -----------------------------
def predict_disease(symptoms):
    input_vector = [0] * len(symptoms_list)

    for symptom in symptoms:
        if symptom in symptoms_list:
            index = symptoms_list.index(symptom)
            input_vector[index] = 1

    prediction = model.predict([input_vector])
    return prediction[0]


def get_medicine(disease):
    disease = disease.lower()
    medicine_df["prognosis"] = medicine_df["prognosis"].str.lower()

    row = medicine_df[medicine_df["prognosis"] == disease]

    if not row.empty:
        return row["medicine"].values[0], row["precaution"].values[0]
    else:
        return "Not Found", "Consult Doctor"


# -----------------------------
# Custom CSS (🔥 Mind-blowing UI)
# -----------------------------
st.markdown("""
<style>
body {
    background-color: #0f172a;
}

.main {
    background: linear-gradient(135deg, #1e293b, #0f172a);
    color: white;
}

h1 {
    text-align: center;
    color: #38bdf8;
    font-size: 40px;
}

.stButton>button {
    background: linear-gradient(90deg, #38bdf8, #6366f1);
    color: white;
    font-size: 18px;
    border-radius: 10px;
    padding: 10px 20px;
    border: none;
}

.result-box {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
    margin-top: 20px;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.5);
}

.footer {
    text-align: center;
    margin-top: 50px;
    color: gray;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# UI
# -----------------------------
st.markdown("<h1>💊 AI Medicine Recommendation System</h1>", unsafe_allow_html=True)

st.write("### 🩺 Select your symptoms:")

selected_symptoms = st.multiselect("", symptoms_list)

if st.button("🔍 Predict Now"):

    if len(selected_symptoms) == 0:
        st.warning("⚠️ Please select at least one symptom")
    else:
        disease = predict_disease(selected_symptoms)
        medicine, precaution = get_medicine(disease)

        st.markdown(f"""
        <div class="result-box">
            <h2>🧬 Predicted Disease: {disease}</h2>
            <h3>💊 Medicine: {medicine}</h3>
            <h3>🛡️ Precaution: {precaution}</h3>
        </div>
        """, unsafe_allow_html=True)

        st.warning("⚠️ This is an AI prediction. Please consult a doctor.")

