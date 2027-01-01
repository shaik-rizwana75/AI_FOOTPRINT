import streamlit as st

st.set_page_config(
    page_title="AI FOOTPRINT",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 AI FOOTPRINT")
st.subheader("AI Environmental Impact Estimation Platform")

st.write(
    "Estimate the environmental impact "
    "of Artificial Intelligence workloads."
)

st.info("Welcome to AI FOOTPRINT!")

st.header("⚡ Environmental Impact Calculator")

st.write("Enter your AI workload details below.")

power = st.number_input(
    "Power consumption (Watts)",
    min_value=0.0,
    value=500.0
)

hours = st.number_input(
    "Running time (Hours)",
    min_value=0.0,
    value=2.0
)

carbon_factor = st.number_input(
    "Electricity carbon intensity (kg CO2/kWh)",
    min_value=0.0,
    value=0.7
)

water_factor = st.number_input(
    "Water intensity (Litres/kWh)",
    min_value=0.0,
    value=1.8
)

if st.button("Calculate Environmental Impact"):

    electricity = (power * hours) / 1000

    carbon = electricity * carbon_factor

    water = electricity * water_factor

    st.header("📊 Estimation Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Electricity",
        f"{electricity:.3f} kWh"
    )

    col2.metric(
        "Carbon Emissions",
        f"{carbon:.3f} kg CO2"
    )

    col3.metric(
        "Water Footprint",
        f"{water:.3f} Litres"
    )

    st.success("Environmental impact calculated!")

st.markdown("---")

st.caption(
    "AI FOOTPRINT | AI Environmental Impact Estimation Platform"
)