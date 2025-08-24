import streamlit as st
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from test_portia import analyze_email


st.set_page_config(page_title="PhishDetectAI", layout="centered")
st.markdown("<h1 style='text-align: center; color: #5EA9FF;'>PhishDetectAI</h1>", unsafe_allow_html=True)
st.markdown("### Detect scam emails in seconds!")

email_text = st.text_area("Paste your email content here:")

if st.button("Analyze Email"):
    if email_text.strip() == "":
        st.warning("Please enter an email to analyze!")
    else:
        with st.spinner("Analyzing with Portia AI..."):
            probability, reasoning, summary, run_id, plan_id = analyze_email(email_text)

        
        st.markdown(f"### Scam Probability: {probability}%")
        color = "#00FF00" if probability < 30 else "#FFA500" if probability < 70 else "#FF0000"
        st.markdown(
            f"""
            <div style='width:150px; height:150px; border-radius:50%; background:{color};
                        display:flex; align-items:center; justify-content:center; margin:auto;'>
                <span style='font-size:32px; color:white;'>{probability}%</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        
        st.markdown("### Reasoning:")
        for reason in reasoning:
            st.markdown(f"- {reason}")

        
        st.markdown("### Summary:")
        st.info(summary)

      
        st.caption(f"Run ID: {run_id} | Plan ID: {plan_id}")
