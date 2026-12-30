
import streamlit as st

st.set_page_config(
    page_title="AI FOOTPRINT",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 AI FOOTPRINT")

st.subheader("AI Environmental Impact Estimation Platform")

st.write(
    "Understanding and estimating the environmental "
    "impact of Artificial Intelligence workloads."
)

st.info("Welcome to AI FOOTPRINT!")

st.markdown("""
### What can this platform do?

- Estimate electricity consumption.
- Estimate carbon emissions.
- Estimate associated water footprint.
- Compare AI workloads.
- Recommend lower-impact alternatives.
""")
