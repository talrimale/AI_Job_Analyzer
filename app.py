import streamlit as st
from scraper import extract_page_content
from analyzer import analyze_job_description

# Page configuration for mobile-friendly view
st.set_page_config(page_title="AI Job Analyzer", layout="centered")

st.title("💼 AI Job Analyzer")
st.write("Enter a job URL below to extract and analyze its core requirements instantly using Llama 3.")

# Input section
job_url = st.text_input("Job Opportunity URL:", placeholder="https://example.com/job/...")

if st.button("Analyze Job", type="primary"):
    if job_url:
        with st.spinner("Extracting job data from website..."):
            job_text = extract_page_content(job_url)
            
        with st.spinner("Analyzing requirements with Llama 3..."):
            try:
                result = analyze_job_description(job_text)
                
                # Success output UI
                st.success("Analysis Complete!")
                st.subheader(f"🔍 {result.job_title}")
                
                st.markdown(f"**Required Education:** {result.required_education}")
                st.markdown(f"**Experience Years:** {result.experience_years}")
                
                st.subheader("📋 Core Requirements")
                for req in result.core_requirements:
                    st.markdown(f"- {req}")
                    
            except Exception as e:
                st.error(f"An error occurred during analysis: {str(e)}")
    else:
        st.warning("Please enter a valid URL first.")