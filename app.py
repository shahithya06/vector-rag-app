import streamlit as st
import pandas as pd
from corrective_rag import corrective_retrieve
from risk_engine import assess_risk

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Contract Risk Navigator",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------
# Custom Styling
# ---------------------------
st.markdown("""
<style>
.main-title {
    font-size:28px;
    font-weight:600;
}
.metric-card {
    padding: 15px;
    border-radius: 10px;
    background-color: #f5f7fa;
}
.high-risk { color: #d62728; font-weight: bold; }
.medium-risk { color: #ff7f0e; font-weight: bold; }
.low-risk { color: #2ca02c; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Header
# ---------------------------
st.markdown('<div class="main-title">Enterprise Contract Intelligence & Risk Navigator</div>', unsafe_allow_html=True)
st.caption("AI-powered semantic clause analysis with corrective retrieval and risk scoring")

# ---------------------------
# Sidebar
# ---------------------------
st.sidebar.header("🔎 Search & Filters")

query = st.sidebar.text_input("Ask a contract question")

top_k = st.sidebar.slider("Number of clauses to retrieve", 1, 10, 5)

selected_risk = st.sidebar.multiselect(
    "Filter by Risk Level",
    ["High Risk", "Medium Risk", "Low Risk"]
)

analyze_button = st.sidebar.button("Analyze Contracts")

# ---------------------------
# Main Logic
# ---------------------------
if analyze_button and query:

    with st.spinner("Analyzing contracts using semantic retrieval..."):
        results = corrective_retrieve(query)

        report_data = []

        for clause, meta, confidence in results:
            risk, action = assess_risk(clause, meta["clause_type"])

            report_data.append({
                "Vendor": meta["vendor"],
                "Jurisdiction": meta["jurisdiction"],
                "Clause Type": meta["clause_type"],
                "Clause Excerpt": clause,
                "Risk Severity": risk,
                "Recommended Action": action
            })

        df = pd.DataFrame(report_data)

        if selected_risk:
            df = df[df["Risk Severity"].isin(selected_risk)]

    # ---------------------------
    # KPI Metrics
    # ---------------------------
    col1, col2, col3 = st.columns(3)

    high_count = len(df[df["Risk Severity"] == "High Risk"])
    medium_count = len(df[df["Risk Severity"] == "Medium Risk"])
    low_count = len(df[df["Risk Severity"] == "Low Risk"])

    col1.metric("🔴 High Risk Clauses", high_count)
    col2.metric("🟠 Medium Risk Clauses", medium_count)
    col3.metric("🟢 Low Risk Clauses", low_count)

    st.markdown("---")

    # ---------------------------
    # Results Table
    # ---------------------------
    st.subheader("📄 Risk Analysis Report")

    if df.empty:
        st.warning("No clauses matched your query.")
    else:
        styled_df = df.style.applymap(
            lambda x: "color: red;" if x == "High Risk"
            else "color: orange;" if x == "Medium Risk"
            else "color: green;" if x == "Low Risk"
            else "",
            subset=["Risk Severity"]
        )

        st.dataframe(styled_df, use_container_width=True)

        # ---------------------------
        # Expandable Clause View
        # ---------------------------
        st.subheader("🔍 Detailed Clause Review")

        for index, row in df.iterrows():
            with st.expander(f"{row['Vendor']} - {row['Clause Type']} ({row['Risk Severity']})"):
                st.write("**Clause Text:**")
                st.write(row["Clause Excerpt"])
                st.write("**Recommended Action:**")
                st.info(row["Recommended Action"])