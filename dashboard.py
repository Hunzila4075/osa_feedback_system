import streamlit as st
import plotly.express as px
import pandas as pd
from db_connector import DBConnector
from escalation import EscalationHandler

st.set_page_config(
    page_title="OSA Feedback Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 36px;
    font-weight: 700;
    color: #56BB4B;
}
.sub-title {
    font-size: 16px;
    color: #9CA3AF;
    margin-bottom: 25px;
}
.metric-card {
    background-color: #0D283A;
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    border: 1px solid #1C3A4A;
}
.metric-number {
    font-size: 32px;
    font-weight: 700;
    color: #56BB4B;
}
.metric-label {
    font-size: 14px;
    color: #9CA3AF;
}
</style>
""", unsafe_allow_html=True)

db = DBConnector()

st.markdown('<p class="main-title">📊 OSA Client Portal — Feedback & Sentiment Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Automated Feedback Analysis & Escalation System</p>', unsafe_allow_html=True)

st.sidebar.title("🧭 Navigation")
page = st.sidebar.selectbox("Go To", [
    "📊 Dashboard",
    "➕ Submit Feedback",
    "🚨 Escalation Logs",
    "📈 Sentiment Trend"
])

if page == "📊 Dashboard":
    feedback = db.get_all_feedback()
    escalations = db.get_all_escalations()

    total = len(feedback)
    positive = sum(1 for f in feedback if f[3] == "Positive")
    negative = sum(1 for f in feedback if f[3] == "Negative")
    neutral = sum(1 for f in feedback if f[3] == "Neutral")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'<div class="metric-card"><div class="metric-number">{total}</div><div class="metric-label">Total Feedback</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><div class="metric-number">{positive}</div><div class="metric-label">Positive</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="metric-card"><div class="metric-number">{neutral}</div><div class="metric-label">Neutral</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown(f'<div class="metric-card"><div class="metric-number">{negative}</div><div class="metric-label">Negative</div></div>', unsafe_allow_html=True)

    st.write("")
    st.subheader("📋 All Feedback")
    if feedback:
        df = pd.DataFrame(feedback, columns=[
            "ID", "Client", "Feedback", "Sentiment", "Score", "Submitted At"
        ])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No feedback found!")

elif page == "➕ Submit Feedback":
    st.subheader("Submit New Client Feedback")
    client_name = st.text_input("Client Name")
    feedback_text = st.text_area("Feedback Message")

    if st.button("🚀 Submit Feedback", use_container_width=True):
        if client_name and feedback_text:
            handler = EscalationHandler()
            handler.process_new_feedback(client_name, feedback_text)
            st.success("✅ Feedback submitted and analyzed!")
            st.rerun()
        else:
            st.error("⚠️ Please fill all fields!")

elif page == "🚨 Escalation Logs":
    st.subheader("Auto-Generated Escalation Emails")
    escalations = db.get_all_escalations()
    if escalations:
        df = pd.DataFrame(escalations, columns=[
            "ID", "Feedback ID", "Subject", "Body", "Status", "Created At"
        ])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No escalations found!")

elif page == "📈 Sentiment Trend":
    st.subheader("Sentiment Distribution")
    feedback = db.get_all_feedback()

    if feedback:
        df = pd.DataFrame(feedback, columns=[
            "ID", "Client", "Feedback", "Sentiment", "Score", "Submitted At"
        ])

        st.sidebar.markdown("## 🔍 Filters")
        sentiment_filter = st.sidebar.multiselect(
            "Filter by Sentiment",
            options=["Positive", "Neutral", "Negative"],
            default=["Positive", "Neutral", "Negative"]
        )

        client_filter = st.sidebar.text_input("Filter by Client Name")

        if sentiment_filter:
            df = df[df["Sentiment"].isin(sentiment_filter)]

        if client_filter:
            df = df[df["Client"].str.contains(client_filter, case=False)]

        sentiment_counts = df["Sentiment"].value_counts().reset_index()
        sentiment_counts.columns = ["Sentiment", "Count"]

        fig = px.pie(
            sentiment_counts,
            values="Count",
            names="Sentiment",
            color="Sentiment",
            color_discrete_map={
                "Positive": "#56BB4B",
                "Neutral":  "#9AA9B1",
                "Negative": "#0D283A"
            }
        )
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Sentiment Score Over Time")
        fig2 = px.line(
            df,
            x="Submitted At",
            y="Score",
            color="Sentiment",
            markers=True,
            color_discrete_map={
                "Positive": "#56BB4B",
                "Neutral":  "#9AA9B1",
                "Negative": "#0D283A"
            }
        )
        st.plotly_chart(fig2, use_container_width=True)

    else:
        st.info("No feedback data available!")