
import streamlit as st
import openai
import os

st.set_page_config(page_title="P.R.A.B. — Predictive Referral Analysis for Brain & Spine")

st.markdown("""
# 🧠 P.R.A.B.
### Predictive Referral Analysis for Brain & Spine  
_Designed by Mr Malhotra_
""")

api_key = st.text_input("🔑 Enter your OpenAI API Key", type="password")

referral_input = st.text_area("Paste neurosurgical referral text here:", height=300)
generate = st.button("Generate response")

if generate:
    if not api_key:
        st.error("Please enter your OpenAI API key.")
    elif not referral_input.strip():
        st.error("Please paste a referral.")
    else:
        try:
            openai.api_key = api_key
            system_msg = """You are a registrar-grade neurosurgical triage assistant. Generate a response using the strict PRAB format:
- Use this structure: Age/Gender, Presenting symptoms + duration, PMH, MH (relevant only), SH, O/e, Imaging, 🔴🟠🟢 triage, Plan
- Do NOT include escalation, neuro obs, re-referring, or conditional advice
- Only request missing critical info (e.g. MRI, bloods, PVR)
- Keep plan concise and registrar-style
- End with direct plan only (no summaries)
"""
            messages = [
                {"role": "system", "content": system_msg},
                {"role": "user", "content": referral_input.strip()}
            ]
            with st.spinner("Generating..."):
                response = openai.ChatCompletion.create(
                    model="gpt-4",
                    messages=messages,
                    temperature=0.2
                )
            output = response['choices'][0]['message']['content']
            st.markdown("### 🧾 Generated Response")
            st.text_area(label="", value=output, height=300)
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
