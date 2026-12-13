from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"

# Page configuration
st.set_page_config(
    page_title="AtmoGraph Dashboard",
    page_icon="🌐",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
h1 {
    color: #17365D;
}
div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)


# Load dataset
@st.cache_data
def load_data():
    file_path = DATA_DIR / "cleaned_supply_chain.csv"

    if file_path.exists():
        return pd.read_csv(file_path)

    return None


df = load_data()


# Dashboard Header
st.title("🌐 AtmoGraph")
st.subheader("Supply Chain Ripple Effect Predictor")

st.markdown("""
AI-powered platform for analyzing supply chain disruptions,
predicting recovery time and understanding supply chain risks.
""")

st.divider()


if df is None:

    st.error("Dataset not found!")

    st.info(
        "Please place cleaned_supply_chain.csv "
        "inside the data folder."
    )

    st.stop()


# Sidebar
st.sidebar.title("AtmoGraph Navigation")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Overview",
        "Disruption Analysis",
        "Recovery Analysis",
        "Risk Analysis",
        "Dataset"
    ]
)


# OVERVIEW PAGE
if page == "Overview":

    st.header("📊 Project Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        f"{len(df):,}"
    )

    col2.metric(
        "Industries",
        df["industry"].nunique()
    )

    col3.metric(
        "Disruption Types",
        df["disruption_type"].nunique()
    )

    col4.metric(
        "Average Recovery",
        f"{df['full_recovery_days'].mean():.2f} Days"
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Disruption Distribution")

        fig = px.pie(
            df,
            names="disruption_type",
            title="Types of Supply Chain Disruptions",
            hole=0.4
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Industry Analysis")

        industry = df["industry"].value_counts().reset_index()

        industry.columns = ["Industry", "Count"]

        fig = px.bar(
            industry.head(10),
            x="Industry",
            y="Count",
            title="Top 10 Industries"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# DISRUPTION ANALYSIS
elif page == "Disruption Analysis":

    st.header("⚠️ Disruption Analysis")

    disruption = df["disruption_type"].value_counts().reset_index()

    disruption.columns = ["Disruption", "Count"]

    fig = px.bar(
        disruption,
        x="Disruption",
        y="Count",
        color="Count",
        title="Supply Chain Disruption Analysis"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    if "production_impact_pct" in df.columns:

        fig = px.histogram(
            df,
            x="production_impact_pct",
            title="Production Impact Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# RECOVERY ANALYSIS
elif page == "Recovery Analysis":

    st.header("🔄 Recovery Time Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Recovery",
        f"{df['full_recovery_days'].mean():.2f} Days"
    )

    col2.metric(
        "Minimum Recovery",
        f"{df['full_recovery_days'].min():.0f} Days"
    )

    col3.metric(
        "Maximum Recovery",
        f"{df['full_recovery_days'].max():.0f} Days"
    )

    fig = px.histogram(
        df,
        x="full_recovery_days",
        nbins=30,
        title="Recovery Time Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    recovery = df.groupby(
        "disruption_type"
    )["full_recovery_days"].mean().reset_index()

    fig = px.bar(
        recovery,
        x="disruption_type",
        y="full_recovery_days",
        color="full_recovery_days",
        title="Average Recovery by Disruption Type"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# RISK ANALYSIS
elif page == "Risk Analysis":

    st.header("🚨 Supply Chain Risk Analysis")

    risk_file = OUTPUT_DIR / "risk_analysis_output.csv"

    if risk_file.exists():

        risk_df = pd.read_csv(risk_file)

        st.success("Risk analysis data loaded successfully!")

        st.dataframe(
            risk_df.head(100),
            use_container_width=True
        )

        risk_column = next(
            (
                col for col in risk_df.columns
                if "risk" in col.lower() or "level" in col.lower()
            ),
            None
        )

        if risk_column:

            fig = px.pie(
                risk_df,
                names=risk_column,
                title="Risk Level Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:

        st.warning(
            "Risk analysis output file not found in outputs folder."
        )


# DATASET PAGE
elif page == "Dataset":

    st.header("📁 Supply Chain Dataset")

    st.write("Dataset Shape:", df.shape)

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(100),
        use_container_width=True
    )

    st.subheader("Dataset Statistics")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )


# Footer
st.divider()

st.markdown(
    """
    <center>
    <h4>AtmoGraph | Supply Chain Intelligence</h4>
    <p>AI & Machine Learning Project</p>
    </center>
    """,
    unsafe_allow_html=True
)