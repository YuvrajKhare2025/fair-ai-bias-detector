# 🏆 Hackathon Survival Guide: FairAI (Unbiased Decision Simulator)

This document contains everything you need to win your hackathon with the Unbiased AI project. 

---

## 1. Project Architecture (Simple Explanation)
The system follows a simple client-serverless architecture perfect for a 24-hour hackathon.
*   **Data Ingestion Layer:** Streamlit file uploader reads raw CSV data into a Pandas DataFrame.
*   **Core Logic Layer (Bias Engine):** 
    *   Slices data based on user-selected protected attributes (e.g., Gender).
    *   Calculates statistical parity difference (selection rate differences between demographics).
*   **Mitigation Simulator:** A mathematical transformation module that simulates re-weighting or demographic parity to force equal selection rates, simulating a "debiased" AI model.
*   **Presentation Layer:** Streamlit UI using Plotly for dynamic, interactive charting and generative text boxes for AI Explanations.

---

## 2. Step-by-Step Implementation Guide
1.  **Setting up environment:** Make sure you have python installed. Run `pip install streamlit pandas plotly`.
2.  **App Structure:** Review `app.py`. It uses `st.sidebar` for inputs and main columns for dashboards.
3.  **To Run:** Open your terminal, navigate to the folder (`cd /path/to/unbiased-ai-decision`) and run `streamlit run app.py`. This will pop open a browser window on `localhost:8501`.
4.  **Testing:** Upload `sample_data.csv`. Set Target to `Loan_Approved` and Protected Attribute to `Gender`.
5.  **Customizing:** You can tweak the CSS styles inside `app.py` under the `st.markdown("<style>...")` block to match any color scheme you want.

---

## 3. UI Design Suggestions
*   **Theme:** Use a "Dark Theme" (Streamlit natively supports this in settings) to feel developer-centric and professional.
*   **Colors:** Use semantic colors. *Red* for bias detected (danger), *Green* for fair/simulated results (success). This makes the demo visually intuitive without reading lines of text.
*   **Layout:** Keep inputs restricted to the left sidebar so the right canvas is focused entirely on the beautiful charts and AI explanations.

---

## 4. Demo Video Script (What to say)

**[0:00 - Introduction (Camera on you)]**
"Hi everyone, I'm [Your Name], and for the Unbiased AI Decision track, I built **FairAI**—an interactive audit engine that detects hidden prejudice in data."

**[0:10 - Screen share Streamlit App]**
"AI models meant for hiring or loans often adopt human biases hidden in historical datasets. Our platform flags this instantly. Watch this: I'll upload a standard historic loan dataset." *(Upload sample_data.csv)*

**[0:20 - Select Data]**
"You can see the general stats here. Now, I suspect the system was biased. I'll select the decision target as `Loan_Approved` and check the protected attribute `Gender`."

**[0:30 - Show Graphs]**
"Immediately, the AI Bias Detector flags a warning. See this chart? It visually exposes a glaring gap: Male applicants are approved radically more often than Female applicants, despite similar financial profiles. The AI text generates a clear explanation why this happened."

**[0:45 - The Simulation]**
"But we don't just point out problems; we fix them. I'll click 'Run Mitigation Simulation'. Our engine mathematically recalculates the threshold needed to enforce parity. As you can see on the new chart, the model outcomes are shifted to be perfectly equitable."

**[1:00 - Conclusion]**
"FairAI proves that with the right transparency tools, we can stop AI from inheriting human flaws. Thank you!"

---

## 5. PPT Content (Short Version)

**Slide 1: Title Slide**
*   **Headline:** FairAI: The Unbiased Decision Simulator
*   **Subheadline:** Empowering ethical AI by detecting and mitigating hidden demographic bias.

**Slide 2: The Problem**
*   **Bullet 1:** AI is trusted with life-changing decisions (loans, jobs, justice).
*   **Bullet 2:** Machine Learning models blindly inherit societal bias from historical data.
*   **Bullet 3:** Non-technical domain experts lack tools to audit AI fairly.

**Slide 3: Our Solution**
*   **Point 1:** NO-CODE BIAS AUDIT - Upload a dataset, instantly see outcome disparities.
*   **Point 2:** AI EXPLAINABILITY - Automatically generates human-readable root causes for unfairness.
*   **Point 3:** WHAT-IF SIMULATION - Instantly simulates how the world would look if the historical bias was algorithmically mitigated.

**Slide 4: Tech Stack & Architecture**
*   Python / Data Science stack.
*   Streamlit for rapid frontend iteration.
*   Pandas & Plotly for core data processing and dynamic UI elements.

**Slide 5: Why It Matters (Judging Criteria Focus)**
*   **Innovation:** Interactive simulation rather than just static dashboarding.
*   **Impact:** Directly ensures marginalized groups are protected in automated decision making.
*   **Next Steps:** Connect to live API pipelines to block biased models from deploying!
