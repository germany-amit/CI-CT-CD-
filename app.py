import time
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# ---- Define 20 Steps ----
pipeline_steps = [
    "ML Model File Loaded",
    "ELT Data Set Loaded",
    "Code Pushed to Repo",
    "Pull Request Created",
    "Unit Tests Executed",
    "Integration Tests Executed",
    "Data Validation",
    "Security Scan",
    "Environment Build",
    "Artifact Stored",
    "Model Training Pipeline Run",
    "Model Validation (Accuracy, Recall)",
    "Performance Test (Latency)",
    "Bias & Ethics Check",
    "Test Report Generated",
    "Deploy to Staging",
    "Shadow Deployment",
    "Deploy to Production",
    "Monitoring & Drift Detection",
    "Feedback Loop & Retraining Trigger"
]

# ---- Demo Status ----
demo_status = [
    "✅ ML Model File (demo.py) loaded",
    "✅ ELT Data Set (sample.csv) loaded",
    "✅ Code pushed to GitHub",
    "✅ Pull request created & approved",
    "✅ Unit tests passed (12/12)",
    "✅ Integration tests passed",
    "✅ Data validation successful",
    "✅ Security scan passed",
    "✅ Environment build successful",
    "✅ Artifact stored in registry",
    "✅ Model trained (epoch=5)",
    "✅ Validation passed (Accuracy=92%)",
    "✅ Latency test passed (50ms avg)",
    "⚠️ Bias check warning (dataset imbalance found)",
    "✅ Test report generated",
    "✅ Staging deployment successful",
    "✅ Shadow deployment running",
    "✅ Production deployment successful",
    "✅ Monitoring enabled (no drift detected)",
    "🚀 Feedback loop active – system ready"
]

# ---- Streamlit UI ----
st.set_page_config(page_title="CI/CD/CT Pipeline Simulator", layout="wide")
st.title("🔄 CI/CD/CT Pipeline Simulator (Demo)")

st.markdown(
    "This app **simulates a 20-step CI/CD/CT pipeline**. "
    "Upload your own files or leave blank to run the prebuilt demo."
)

# User input
col1, col2 = st.columns(2)
with col1:
    code_input = st.text_input("Upload/Enter ML Model File", placeholder="Leave empty to use demo.py")
with col2:
    dataset_input = st.text_input("Upload/Enter ELT Data Set", placeholder="Leave empty to use sample.csv")

run_button = st.button("▶️ Run 20-Step Pipeline")

# ---- Run Simulator ----
if run_button:
    if not code_input:
        code_input = "ML Model File: demo.py"
    if not dataset_input:
        dataset_input = "ELT Data Set: sample.csv"

    st.success(f"Pipeline started with {code_input} and {dataset_input}.")

    logs = []
    log_placeholder = st.empty()
    graph_placeholder = st.empty()

    for i, step in enumerate(pipeline_steps):
        logs.append(f"Step {i+1}: {demo_status[i]}")
        log_placeholder.text("\n".join(logs))
        time.sleep(0.3)

    # ---- Draw Graph ----
    G = nx.DiGraph()
    for i, step in enumerate(pipeline_steps):
        G.add_node(f"{i+1}")
        if i > 0:
            G.add_edge(f"{i}", f"{i+1}")

    plt.figure(figsize=(14, 7))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=1200, node_color="lightgreen", font_size=8, font_weight="bold")
    nx.draw_networkx_labels(G, pos, labels={str(i+1): f"{i+1}" for i in range(len(pipeline_steps))})
    plt.title("CI/CD/CT 20-Step Pipeline (Simulator)", fontsize=14)
    plt.tight_layout()

    graph_placeholder.pyplot(plt)
    plt.close()
