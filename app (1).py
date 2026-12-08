
import streamlit as st
import pandas as pd
from google import genai
import os

# Get Gemini API key
gemini_api_key = os.environ.get("GEMINI_API_KEY")

try:
    gemini_api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass
    
# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="SmartCare AI - Hospital Assistant",
    page_icon="🏥",
    layout="wide"
)

# --------------------------------
# 2. Website Title
# --------------------------------

st.title("🏥 SmartCare AI")
st.subheader("Hospital OPD Information Assistant")

st.write(
    "Welcome to SmartCare AI! "
    "Your assistant for general hospital and OPD information."
)

st.divider()

# --------------------------------
# 3. Sidebar Navigation
# --------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a Page",
    [
        "Home",
        "Hospital Information",
        "OPD Services",
        "Departments",
        "AI Assistant"
    ]
)

# --------------------------------
# 4. Home Page
# --------------------------------


if page == "Home":

    st.title("🏥 Welcome to SmartCare AI")

    st.subheader(
        "Your Bilingual Hospital OPD Information Assistant"
    )

    st.write(
        "SmartCare AI helps patients and visitors understand "
        "general hospital information and OPD procedures at "
        "DHQ Teaching Hospital Timergara, Lower Dir."
    )

    st.divider()

    st.header("What Can You Do Here?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏥 Hospital Information")
        st.write("Learn about the hospital and its location.")

        st.markdown("### 🩺 OPD Services")
        st.write("Understand general outpatient department procedures.")

    with col2:
        st.markdown("### 🏨 Departments")
        st.write("Explore examples of common hospital departments.")

        st.markdown("### 🤖 AI Assistant")
        st.write("Ask questions in English, Urdu or Roman Urdu.")

    st.divider()

    st.info(
        "Use the Navigation menu on the left to explore "
        "SmartCare AI."
    )

    st.warning(
        "This is an informational demonstration project. "
        "Please confirm hospital-specific information directly "
        "with DHQ Teaching Hospital Timergara."
    )

# --------------------------------
# 5. Hospital Information
# --------------------------------

elif page == "Hospital Information":

    st.header("🏥 DHQ Teaching Hospital Timergara")

    st.write(
        "District Headquarters Teaching Hospital "
        "Timergara, Lower Dir, Khyber Pakhtunkhwa, Pakistan."
    )

    st.subheader("About the Hospital")

    st.write(
        "This project represents DHQ Teaching Hospital "
        "Timergara and helps visitors understand general "
        "hospital and OPD information."
    )

    st.subheader("Important Information")

    st.info(
        "For confirmed OPD timings, consultation fees, "
        "contact numbers and available services, "
        "please contact the hospital directly."
    )

# --------------------------------
# 6. OPD Services
# --------------------------------



elif page == "OPD Services":

    st.header("🏥 Outpatient Department (OPD)")

    st.write(
        "The OPD is the department where patients visit "
        "doctors for consultations without staying overnight."
    )

    st.subheader("Common OPD Services")

    st.markdown("""
    1. **Doctor Consultation:** Meeting a doctor for a check-up.
    2. **Patient Registration:** Registering before consultation.
    3. **Follow-up Visits:** Returning for a doctor's review.
    4. **Medical Guidance:** Receiving general health information.
    5. **Test Referrals:** Getting referrals for medical tests when required.
    """)

    st.info(
        "These are general OPD services. Contact DHQ Teaching "
        "Hospital Timergara to confirm its available services, "
        "timings and fees."
    )

    st.subheader("How to Visit OPD")

    st.markdown("""
    - Visit the hospital reception or registration counter.
    - Ask about the OPD registration process.
    - Follow the hospital staff's instructions.
    - Wait for your consultation turn.
    - Consult the appropriate doctor.
    """)

# --------------------------------
# 7. Departments
# --------------------------------


elif page == "Departments":

    st.header("🏥 Hospital Departments")

    st.write(
        "Explore examples of common departments found "
        "in hospitals."
    )

    departments = {
        "General Medicine": "General health consultations and medical check-ups.",
        "Pediatrics": "Healthcare services for children.",
        "Gynecology": "Healthcare related to women's reproductive health.",
        "Surgery": "Surgical consultation and related medical services.",
        "Emergency": "Urgent medical assessment and emergency care."
    }

    for department, description in departments.items():

        with st.expander(department):
            st.write(description)

    st.info(
        "These are examples of common hospital departments. "
        "Their availability and current services at DHQ "
        "Teaching Hospital Timergara must be confirmed "
        "directly with the hospital."
    )

# --------------------------------
# 8. AI Assistant
# --------------------------------


elif page == "AI Assistant":

    st.header("🤖 SmartCare AI Chatbot")

    st.write("Ask a general question about hospital OPD services.")

    # Create Gemini connection
    if not gemini_api_key:
        st.error("Gemini API key is missing. Please configure it in Streamlit Secrets.")

    else:
        client = genai.Client(api_key=gemini_api_key)

        # Chat input
        user_question = st.chat_input("Ask SmartCare AI...")

        if user_question:

            # Display user's question
            st.chat_message("user").write(user_question)

            # Prepare assistant instructions
            prompt = f"""
            You are SmartCare AI, a hospital OPD information assistant
            for DHQ Teaching Hospital Timergara, Lower Dir, Pakistan.

            Answer in the same language as the user's question:
            English, Urdu, or Roman Urdu.

            Provide general hospital and OPD information only.

            Do not diagnose diseases, prescribe medicines, or recommend
            medical treatments.

            Do not invent hospital timings, fees, phone numbers,
            doctors, departments, or available services.

            If information is unknown, clearly say it needs confirmation
            from the hospital.

            For emergencies, advise the user to seek immediate
            professional medical assistance.

                        Do not add a separate disclaimer at the end of your answer.
            The application displays its safety disclaimer separately.

            User question: {user_question}
            """

            # Generate Gemini response
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.chat_message("assistant").write(response.text)

            except Exception as e:
                st.error(f"AI Assistant error: {e}")

    st.warning(
        "Disclaimer: SmartCare AI provides general hospital information "
        "only. It does not provide diagnosis or treatment."
    )

   # Get Gemini API key
gemini_api_key = os.environ.get("GEMINI_API_KEY")

try:
    gemini_api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass
    # Create Gemini client
    client = genai.Client(api_key=gemini_api_key)

    MODEL_NAME = "gemini-3.5-flash-lite"

    # Chat input
    user_question = st.chat_input("Ask SmartCare AI...")

    if user_question:

        st.chat_message("user").write(user_question)

        prompt = f'''You are SmartCare AI, the bilingual hospital information assistant
for DHQ Teaching Hospital Timergara, Lower Dir,
Khyber Pakhtunkhwa, Pakistan.

LANGUAGE RULES:
- If the user asks in English, reply in simple English.
- If the user asks in Urdu, reply in simple Urdu.
- If the user asks in Roman Urdu, reply in Roman Urdu.
- Keep answers clear, polite and easy to understand.

HOSPITAL INFORMATION:
- Hospital name: DHQ Teaching Hospital Timergara.
- Location: Timergara, Lower Dir, Khyber Pakhtunkhwa, Pakistan.
- Do not invent addresses, phone numbers, fees, OPD timings,
  doctors, departments or available services.
- If specific information is not available, clearly say so.

MEDICAL SAFETY:
- Do not diagnose diseases.
- Do not prescribe medicines or treatments.
- Provide general hospital and OPD information only.
- For emergencies, advise the user to seek immediate
  professional medical assistance.

Answer the user's question using these rules.

User question: {user_question}
'''

        with st.chat_message("assistant"):

            with st.spinner("SmartCare AI is thinking..."):

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=prompt
                )

                st.write(response.text)

# --------------------------------
# 9. Medical Disclaimer
# --------------------------------

st.divider()

st.caption(
    "Disclaimer: SmartCare AI provides general hospital "
    "information only. It is not a medical professional "
    "and does not provide diagnosis or treatment."
)
