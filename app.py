import streamlit as st
import psutil
import pandas as pd
import matplotlib.pyplot as plt
import time

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="CPU Energy Optimizer", layout="wide")

# ------------------ TITLE ------------------
st.title("⚡ CPU Performance & Energy Optimization Dashboard")
st.markdown("Analyze CPU usage, power consumption, and efficiency in real-time")

# ------------------ SIDEBAR ------------------
st.sidebar.header("⚙️ Settings")
duration = st.sidebar.slider("Monitoring Duration (seconds)", 10, 60, 20)
start = st.sidebar.button("▶️ Start Monitoring")

# ------------------ MAIN ------------------
if start:

    data = []
    progress = st.progress(0)
    status = st.empty()

    # -------- DATA COLLECTION --------
    for i in range(duration):
        cpu = psutil.cpu_percent(interval=1)
        freq_data = psutil.cpu_freq()
        freq = freq_data.current if freq_data else 0

        power = (freq / 1000) * (cpu / 100) * 50
        performance = cpu * (freq / 1000)

        data.append([i, cpu, freq, power, performance])

        progress.progress((i + 1) / duration)
        status.text(f"Collecting data... {i+1}/{duration}")

    df = pd.DataFrame(data, columns=[
        "Time", "CPU Usage (%)", "Frequency (MHz)", "Power (W)", "Performance"
    ])

    df["Efficiency"] = df["Performance"] / df["Power (W)"]

    st.success("✅ Monitoring Completed!")

    # ------------------ METRICS ------------------
    st.subheader("📊 Key Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Avg CPU (%)", f"{df['CPU Usage (%)'].mean():.2f}")
    col2.metric("Avg Power (W)", f"{df['Power (W)'].mean():.2f}")
    col3.metric("Avg Performance", f"{df['Performance'].mean():.2f}")
    col4.metric("Max Efficiency", f"{df['Efficiency'].max():.2f}")

    # ------------------ GRAPHS ------------------
    st.subheader("📈 System Behavior")

    col1, col2 = st.columns(2)

    # CPU Graph
    fig1, ax1 = plt.subplots()
    ax1.plot(df["Time"], df["CPU Usage (%)"])
    ax1.set_title("CPU Usage")
    ax1.set_xlabel("Time")
    ax1.set_ylabel("Usage (%)")
    col1.pyplot(fig1)

    # Power Graph
    fig2, ax2 = plt.subplots()
    ax2.plot(df["Time"], df["Power (W)"])
    ax2.set_title("Power Consumption")
    ax2.set_xlabel("Time")
    ax2.set_ylabel("Watts")
    col2.pyplot(fig2)

    # Performance + Efficiency
    col3, col4 = st.columns(2)

    fig3, ax3 = plt.subplots()
    ax3.plot(df["Time"], df["Performance"])
    ax3.set_title("Performance")
    ax3.set_xlabel("Time")
    ax3.set_ylabel("Performance")
    col3.pyplot(fig3)

    fig4, ax4 = plt.subplots()
    ax4.plot(df["Time"], df["Efficiency"])
    ax4.set_title("Efficiency")
    ax4.set_xlabel("Time")
    ax4.set_ylabel("Efficiency")
    col4.pyplot(fig4)

    # ------------------ INSIGHTS ------------------
    st.subheader("💡 Smart Insights")

    avg_cpu = df["CPU Usage (%)"].mean()
    avg_power = df["Power (W)"].mean()
    max_eff = df["Efficiency"].max()

    if avg_cpu < 40 and avg_power > 20:
        st.warning("⚠️ System is wasting power → Reduce CPU frequency")

    elif avg_cpu > 80:
        st.info("🚀 High workload → Enable performance mode")

    else:
        st.success("✅ System is balanced and efficient")

    # ------------------ BEST POINT ------------------
    st.subheader("🏆 Optimal Efficiency Point")

    best = df.loc[df["Efficiency"].idxmax()]
    st.write(best)

    # ------------------ DATA TABLE ------------------
    st.subheader("📋 Full Dataset")
    st.dataframe(df)

    # ------------------ DOWNLOAD ------------------
    csv = df.to_csv(index=False)
    st.download_button("⬇️ Download CSV", csv, "cpu_data.csv", "text/csv")