# FairAI: Unbiased Decision Simulator ⚖️

Detecting and mitigating hidden bias in AI systems to ensure equitable outcomes for everyone.

## The Problem
Many AI and machine learning models in use today (loans, hiring, criminal justice) inadvertently learn societal biases from historical data. This project reveals those biases and provides an interactive simulation to show what a fair, mitigated outcome looks like.

## Features
- **Upload any CSV** dataset to audit it for hidden bias.
- **Select Protected Attributes** (e.g., Gender, Race) to check for disparity mapping against a target decision output.
- **Visual Analytics:** View real-time interactive Plotly graphs showing outcome disparities.
- **AI Explanations:** Automated, beginner-friendly explanations of why bias exists and root cause hypotheses.
- **What-If Simulation:** A 1-click simulation engine showing how demographic parity would rewrite outcomes to neutralize discriminatory criteria.

## Tech Stack
- **Frontend/Backend:** Python, Streamlit
- **Data Handling:** Pandas
- **Visualizations:** Plotly Express

## Local Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install streamlit pandas plotly numpy
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```
4. Upload `sample_data.csv` to see it in action!

## Hackathon Goal
Built for "Unbiased AI Decision" challenges, aiming to maximize real-world impact by providing a no-code audit tool for product managers and AI ethicists.
