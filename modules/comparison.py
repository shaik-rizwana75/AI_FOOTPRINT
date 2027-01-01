import pandas as pd
import streamlit as st


def show_comparison():

    st.header("📊 AI Workload Comparison")

    st.write(
        "Compare the estimated environmental impact "
        "of different AI workloads."
    )

    data = {
        "AI Workload": [
            "Text Generation",
            "Image Generation",
            "Video Generation",
            "Model Training"
        ],
        "Electricity (kWh)": [0.00024, 0.01, 0.05, 100],
        "Carbon (kg CO2e)": [0.00003, 0.005, 0.025, 50],
        "Water (Litres)": [0.00026, 0.002, 0.01, 100]
    }

    df = pd.DataFrame(data)

    st.subheader("Environmental Impact Data")

    st.dataframe(df, use_container_width=True)

    st.subheader("Compare Electricity Consumption")

    st.bar_chart(
        df,
        x="AI Workload",
        y="Electricity (kWh)"
    )

    st.subheader("Compare Carbon Emissions")

    st.bar_chart(
        df,
        x="AI Workload",
        y="Carbon (kg CO2e)"
    )

    st.subheader("Compare Water Footprint")

    st.bar_chart(
        df,
        x="AI Workload",
        y="Water (Litres)"
    )