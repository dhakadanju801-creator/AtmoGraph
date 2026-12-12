import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import pickle
import os
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AtmoGraph | Supply Chain Intelligence",
    page_icon="🌐",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "supply_chain_disruption_recovery.csv"
MODEL_DIR = BASE_DIR / "models"
OUTPUT_DIR = BASE_DIR / "outputs"

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 2rem;
}
.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    if DATA_PATH.exists():
        return pd.read_csv(DATA_PATH)
    return pd.DataFrame()

df = load_data()

# ---------------- LOAD MODEL ----------------

@st.cache_resource
def load_model():
    if not MODEL_DIR.exists():
        return None

    files = list(MODEL_DIR.glob("*.pkl"))

    files = [
        f for f in files
        if "early" not in f.name.lower()
    ]

    for file in files:
        try:
            with open(file, "rb") as f:
                return pickle.load(f)
        except Exception:
            continue

    return None

model = load_model()

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌐 AtmoGraph")

st.sidebar.markdown("### Supply Chain Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Dataset Analysis",
        "Disruption Analysis",
        "Recovery Prediction",
        "Risk Analysis",
        "Knowledge Graph"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("AI-Powered Supply Chain Ripple Effect Predictor")

# ---------------- HOME ----------------

if page == "Home":

    st.title("🌐 AtmoGraph")
    st.subheader("Supply Chain Ripple Effect Predictor")

    st.markdown("""
    AtmoGraph is an AI-powered platform designed to analyze
    supply chain disruptions, predict recovery time and identify
    potential risks across connected businesses and industries.
    """)

    if not df.empty:

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric("Total Records", f"{len(df):,}")

        with c2:
            st.metric(
                "Industries",
                df["industry"].nunique()
                if "industry" in df else "N/A"
            )

        with c3:
            st.metric(
                "Disruption Types",
                df["disruption_type"].nunique()
                if "disruption_type" in df else "N/A"
            )

        with c4:
            st.metric(
                "Average Recovery Days",
                round(df["full_recovery_days"].mean(), 2)
                if "full_recovery_days" in df else "N/A"
            )

        st.markdown("---")

        st.subheader("Supply Chain Dataset Overview")

        st.dataframe(df.head(10), use_container_width=True)

        if "industry" in df.columns:
            industry = df["industry"].value_counts().reset_index()
            industry.columns = ["Industry", "Count"]

            fig = px.pie(
                industry,
                names="Industry",
                values="Count",
                title="Industry Distribution",
                hole=0.4
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.error("Dataset not found. Check your data folder.")

# ---------------- DATASET ANALYSIS ----------------

elif page == "Dataset Analysis":

    st.title("📊 Dataset Analysis")

    if not df.empty:

        st.write("Complete Supply Chain Dataset")

        st.dataframe(df, use_container_width=True)

        c1, c2, c3 = st.columns(3)

        c1.metric("Rows", len(df))
        c2.metric("Columns", len(df.columns))
        c3.metric("Missing Values", int(df.isnull().sum().sum()))

        st.subheader("Statistical Summary")

        st.dataframe(
            df.describe(include="all").T,
            use_container_width=True
        )

        if "full_recovery_days" in df.columns:

            fig = px.histogram(
                df,
                x="full_recovery_days",
                nbins=40,
                title="Recovery Time Distribution",
                color_discrete_sequence=["#636EFA"]
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.error("Dataset unavailable.")

# ---------------- DISRUPTION ANALYSIS ----------------

elif page == "Disruption Analysis":

    st.title("⚠️ Disruption Analysis")

    if not df.empty:

        if "disruption_type" in df.columns:

            counts = df["disruption_type"].value_counts().reset_index()
            counts.columns = ["Disruption Type", "Count"]

            fig = px.bar(
                counts,
                x="Disruption Type",
                y="Count",
                color="Count",
                title="Disruption Type Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        if "disruption_severity" in df.columns:

            severity = df["disruption_severity"].value_counts().reset_index()
            severity.columns = ["Severity", "Count"]

            fig = px.pie(
                severity,
                names="Severity",
                values="Count",
                title="Disruption Severity Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        if all(c in df.columns for c in
               ["industry", "full_recovery_days"]):

            fig = px.box(
                df,
                x="industry",
                y="full_recovery_days",
                title="Recovery Time by Industry"
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.error("Dataset unavailable.")

# ---------------- RECOVERY PREDICTION ----------------

elif page == "Recovery Prediction":

    st.title("🤖 AI Recovery Time Prediction")

    st.write(
        "Predict the expected supply chain recovery time "
        "using the trained Machine Learning model."
    )

    if model is None:

        st.warning(
            "Trained recovery model not found in the models folder. "
            "Please check your model files."
        )

    elif not df.empty:

        st.subheader("Enter Disruption Details")

        input_columns = [
            "disruption_type",
            "industry",
            "supplier_tier",
            "supplier_region",
            "supplier_size",
            "has_backup_supplier",
            "disruption_severity",
            "production_impact_pct",
            "revenue_loss_usd",
            "response_type",
            "response_time_days",
            "partial_recovery_days"
        ]

        row = {}

        col1, col2 = st.columns(2)

        with col1:

            for column in input_columns[:6]:

                if column not in df.columns:
                    continue

                if df[column].dtype == "object":

                    options = df[column].dropna().unique().tolist()

                    row[column] = st.selectbox(
                        column.replace("_", " ").title(),
                        options
                    )

                else:

                    row[column] = st.number_input(
                        column.replace("_", " ").title(),
                        value=float(df[column].median())
                    )

        with col2:

            for column in input_columns[6:]:

                if column not in df.columns:
                    continue

                if df[column].dtype == "object":

                    options = df[column].dropna().unique().tolist()

                    row[column] = st.selectbox(
                        column.replace("_", " ").title(),
                        options
                    )

                else:

                    row[column] = st.number_input(
                        column.replace("_", " ").title(),
                        value=float(df[column].median())
                    )

        if st.button("Predict Recovery Time", type="primary"):

            try:

                features = getattr(model, "feature_names_in_", input_columns)

                input_df = pd.DataFrame([
                    {
                        feature: row.get(
                            feature,
                            df[feature].mode()[0]
                            if feature in df.columns and
                            df[feature].dtype == "object"
                            else df[feature].median()
                            if feature in df.columns
                            else 0
                        )
                        for feature in features
                    }
                ])

                prediction = model.predict(input_df)[0]

                st.success("Prediction Completed!")

                st.metric(
                    "Predicted Recovery Time",
                    f"{prediction:.2f} Days"
                )

            except Exception as e:

                st.error(f"Prediction Error: {e}")

    else:
        st.error("Dataset unavailable.")

# ---------------- RISK ANALYSIS ----------------

elif page == "Risk Analysis":

    st.title("🚨 Supply Chain Risk Analysis")

    if not df.empty:

        if "disruption_severity" in df.columns:

            severity = df["disruption_severity"].value_counts()

            st.subheader("Disruption Severity")

            st.bar_chart(severity)

        if "production_impact_pct" in df.columns:

            st.subheader("Production Impact")

            fig = px.histogram(
                df,
                x="production_impact_pct",
                title="Production Impact Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        if all(c in df.columns for c in
               ["disruption_severity", "revenue_loss_usd"]):

            st.subheader("Revenue Loss by Severity")

            fig = px.box(
                df,
                x="disruption_severity",
                y="revenue_loss_usd",
                title="Revenue Loss Analysis"
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.error("Dataset unavailable.")

# ---------------- KNOWLEDGE GRAPH ----------------

elif page == "Knowledge Graph":

    st.title("🕸️ Supply Chain Knowledge Graph")

    st.write(
        "Explore relationships between businesses, "
        "locations and supply chain entities."
    )

    graph_image = OUTPUT_DIR / "atmograph_knowledge_graph.png"

    if graph_image.exists():

        st.image(
            str(graph_image),
            caption="AtmoGraph Knowledge Graph",
            use_container_width=True
        )

    else:

        st.warning("Knowledge graph image not found.")

    relationships = BASE_DIR / "data" / "processed" / "news_relationships.csv"

    if relationships.exists():

        st.subheader("Extracted Entity Relationships")

        graph_df = pd.read_csv(relationships)

        st.dataframe(graph_df, use_container_width=True)

    else:

        st.info("Relationship data is not available.")

# ---------------- FOOTER ----------------

st.sidebar.markdown("---")
st.sidebar.caption("AtmoGraph | AI & ML Project | 2026")

st.markdown("---")
st.caption("Developed as an AI-powered Supply Chain Intelligence System.")