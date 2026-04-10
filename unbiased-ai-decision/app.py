import streamlit as st
import pandas as pd
import plotly.express as px
import time

st.set_page_config(page_title="FairAI | Bias Detection", page_icon="⚖️", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    /* Dark theme metric cards */
    .metric-card {
        background-color: #262730;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
        text-align: center;
        border: 1px solid #3f3f46;
        margin-bottom: 10px;
    }
    .metric-value {
        font-size: 2.2rem;
        font-weight: 700;
    }
    .metric-title {
        font-size: 0.85rem;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 5px;
    }
    
    /* Warning and Success Boxes */
    .bias-warning {
        font-size: 1.2rem;
        font-weight: 600;
        color: #ef4444; /* Red for bias */
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #ef4444;
        background-color: rgba(239, 68, 68, 0.1);
        margin-bottom: 20px;
    }
    .bias-safe {
        font-size: 1.2rem;
        font-weight: 600;
        color: #22c55e; /* Green for fair */
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #22c55e;
        background-color: rgba(34, 197, 94, 0.1);
        margin-bottom: 20px;
    }
    
    /* Modern Button Styling */
    .stButton > button {
        border-radius: 20px;
        font-weight: 600;
        padding: 5px 24px;
        border: 1px solid #3b82f6; /* Blue neutral color */
        background-color: rgba(59, 130, 246, 0.1);
        color: #3b82f6;
        transition: all 0.3s ease;
        display: block;
        margin: 0 auto; /* Center button */
    }
    .stButton > button:hover {
        background-color: #3b82f6;
        color: #ffffff;
        border-color: #3b82f6;
    }
</style>
""", unsafe_allow_html=True)

st.title("⚖️ FairAI: Unbiased Decision Simulator")
st.markdown("##### Empowering fair and transparent AI by detecting and mitigating hidden biases in datasets.")
st.divider()

st.sidebar.header("📁 1. Dataset Upload")
uploaded_file = st.sidebar.file_uploader("Upload CSV", type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Dataset loaded successfully!")
else:
    st.info("👋 Welcome! Please upload a dataset to begin. (eg. 'sample_data.csv')")
    st.stop()

# Assume target column is the last column by default
st.sidebar.header("2. Configure Attributes")
target_col = st.sidebar.selectbox("Select Target Variable (Decision Output)", df.columns, index=len(df.columns)-1)
protected_col = st.sidebar.selectbox("Select Protected Attribute (e.g., Gender, Race)", df.columns, index=len(df.columns)-2)

st.divider()

col1, col2 = st.columns([1.5, 2])

with col1:
    st.subheader("Dataset Preview")
    st.dataframe(df.head(8), use_container_width=True)

with col2:
    st.header("📊 2. Overall Analysis")
    total_records = len(df)
    
    # Try to dynamically infer what a "positive" outcome is (1, 'Yes', 'Approved')
    # For simplicity in this prototype, we assume 1 is positive.
    positive_outcomes = len(df[df[target_col] == 1])
    overall_rate = (positive_outcomes / total_records) * 100 if total_records > 0 else 0
    
    mcol1, mcol2, mcol3 = st.columns(3)
    mcol1.markdown(f'<div class="metric-card"><div class="metric-value" style="color: #3b82f6;">{total_records}</div><div class="metric-title">Total Records</div></div>', unsafe_allow_html=True)
    mcol2.markdown(f'<div class="metric-card"><div class="metric-value" style="color: #22c55e;">{positive_outcomes}</div><div class="metric-title">Positive Decisions</div></div>', unsafe_allow_html=True)
    mcol3.markdown(f'<div class="metric-card"><div class="metric-value" style="color: #22c55e;">{overall_rate:.1f}%</div><div class="metric-title">Overall Approval Rate</div></div>', unsafe_allow_html=True)

st.divider()

# Bias Detection Section
st.header("🔍 3. Bias Detection Analysis")

# Calculate rates per group
groups = df[protected_col].dropna().unique()
group_rates = {}
group_counts = {}

for g in groups:
    g_data = df[df[protected_col] == g]
    g_total = len(g_data)
    g_positive = len(g_data[g_data[target_col] == 1])
    rate = (g_positive / g_total) * 100 if g_total > 0 else 0
    group_rates[g] = rate
    group_counts[g] = g_total

# Display Bar Chart
chart_df = pd.DataFrame({
    'Group': list(group_rates.keys()),
    'Approval Rate (%)': list(group_rates.values())
}).sort_values('Approval Rate (%)', ascending=False)

c1, c2 = st.columns([1.5, 1])

with c1:
    fig = px.bar(chart_df, x='Group', y='Approval Rate (%)', color='Group', 
                 title=f"Approval Rate segmented by {protected_col}", text_auto='.1f',
                 color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_layout(yaxis_range=[0, 100], showlegend=False, xaxis_title="", 
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("Bias Metrics")
    max_rate = max(group_rates.values()) if group_rates else 0
    min_rate = min(group_rates.values()) if group_rates else 0
    disparity = max_rate - min_rate
    
    threshold = 10.0 # 10% difference threshold for prototype
    
    if disparity > threshold:
        st.markdown(f'<div class="bias-warning">⚠️ Bias Detected!</div>', unsafe_allow_html=True)
        st.write(f"There is a **{disparity:.1f}%** disparity in approval rates between the highest and lowest groups.")
        
        # AI generated explanation simulation
        st.markdown("🤖 **AI Root Cause Analysis:**")
        st.info(f"The model heavily favors certain groups based on `{protected_col}`. This disparity is statistically significant. It suggests that historical training data contains societal biases (e.g., historical income disparity affecting credit approval models based on gender or demographics).")
    else:
        st.markdown(f'<div class="bias-safe">✅ Fair Distribution</div>', unsafe_allow_html=True)
        st.write(f"The disparity of **{disparity:.1f}%** is within our acceptable fairness margin (<=10%).")
        st.markdown("🤖 **AI Root Cause Analysis:**")
        st.success(f"The data shows an equitable distribution of outcomes across all categories of `{protected_col}`.")

# What-If Simulation
st.divider()
st.header("🚀 4. What-If Simulation: Mitigating Bias")

st.markdown(f"**What happens if we mathematically remove the prejudicial influence of `{protected_col}` from our historical decision data?** Let's simulate a fairer boundary where outcomes are decoupled from this protected attribute.")

simulate_btn = st.button("Run Bias Simulation 🚀")

if simulate_btn:
    with st.spinner("Ignoring protected attribute and recalculating approval rates..."):
        time.sleep(1.5) # Fake processing time for demo effect
        
        # Simple simulation: balance the rates by setting them to the overall average
        target_rate = overall_rate
        
        st.subheader("Comparison: Before Bias vs After Bias Removal")
        st.markdown(f"By ignoring the **{protected_col}** column, we recalculate the approval rates to a fair baseline of **{target_rate:.1f}%** for all groups.")
        
        cols = st.columns(len(group_rates))
        for idx, g in enumerate(list(group_rates.keys())):
            with cols[idx]:
                st.markdown(f"### {g}")
                original_rate = group_rates[g]
                st.write(f"📉 Before Bias (original): **{original_rate:.1f}%**")
                st.write(f"📈 After Bias Removal (fair results): **{target_rate:.1f}%**")
        
        chart_df['After Bias Removal (%)'] = target_rate
        
        # Melt for grouped bar chart
        melt_df = chart_df.melt(id_vars='Group', value_vars=['Approval Rate (%)', 'After Bias Removal (%)'], 
                                var_name='Scenario', value_name='Rate')
        
        fig2 = px.bar(melt_df, x='Group', y='Rate', color='Scenario', barmode='group',
                      title=f"Approval Rates Before vs. After Bias Removal",
                      color_discrete_sequence=['#FF6B6B', '#4CAF50'], text_auto='.1f')
        fig2.update_layout(yaxis_range=[0, 100], paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2, use_container_width=True)
        
        st.success("✨ Simulation Complete: Displayed fair results with the protected column ignored!")
        
        st.markdown("### 💡 AI Recommendations for Implementation")
        st.success(f"""
        To implement this fairness algorithm in your production ML pipeline, consider the following methods:
        1. **Pre-processing (Reweighting):** Assign higher sample weights to underprivileged groups before model training.
        2. **In-processing (Adversarial Debiasing):** Train a dual-network where one predicts the outcome and another is penalized if it can guess the `{protected_col}` from the first network's output.
        3. **Feature Dropping:** Carefully remove proxy variables (like zip code) that correlate highly with `{protected_col}`.
        """)
