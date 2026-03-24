import streamlit as st
import psutil
import pandas as pd
import time
import matplotlib.pyplot as plt

# Title
st.title("⚡ CPU Performance & Power Optimization Dashboard")
st.write("Real-time monitoring and intelligent suggestions for energy efficiency")

# Sidebar
st.sidebar.header("Controls")
duration = st.sidebar.slider("Monitoring Duration (seconds)", 10, 60, 20)

start = st.sidebar.button("Start Monitoring")

if start:
    data = []

    st.info("Monitoring started...")

    # Data collection loop
    for i in range(duration):
        cpu_usage = psutil.cpu_percent(interval=1)

        freq_data = psutil.cpu_freq()
        freq = freq_data.current if freq_data else 0

        # Simulated power (since real power is not available)
        power = (freq / 1000) * (cpu_usage / 100) * 50

        # Performance metric
        performance = cpu_usage * (freq / 1000)

        data.append([i, cpu_usage, freq, power, performance])

    # Create DataFrame
    df = pd.DataFrame(data, columns=[
        "Time", "CPU Usage (%)", "Frequency (MHz)", "Power (W)", "Performance"
    ])

    st.success("Monitoring completed!")

    # Show Data
    st.subheader("📊 Collected Data")
    st.dataframe(df)

    # ------------------ GRAPHS ------------------

    st.subheader("📈 Performance Graphs")

    # CPU Usage
    fig1, ax1 = plt.subplots()
    ax1.plot(df["Time"], df["CPU Usage (%)"])
    ax1.set_title("CPU Usage Over Time")
    ax1.set_xlabel("Time")
    ax1.set_ylabel("CPU Usage (%)")
    st.pyplot(fig1)

    # Power
    fig2, ax2 = plt.subplots()
    ax2.plot(df["Time"], df["Power (W)"])
    ax2.set_title("Power Consumption Over Time")
    ax2.set_xlabel("Time")
    ax2.set_ylabel("Power (W)")
    st.pyplot(fig2)

    # Performance
    fig3, ax3 = plt.subplots()
    ax3.plot(df["Time"], df["Performance"])
    ax3.set_title("Performance Over Time")
    ax3.set_xlabel("Time")
    ax3.set_ylabel("Performance")
    st.pyplot(fig3)

    # ------------------ EFFICIENCY ------------------

    df["Efficiency"] = df["Performance"] / df["Power (W)"]

    st.subheader("⚡ Efficiency Over Time")

    fig4, ax4 = plt.subplots()
    ax4.plot(df["Time"], df["Efficiency"])
    ax4.set_title("Efficiency Over Time")
    ax4.set_xlabel("Time")
    ax4.set_ylabel("Efficiency")
    st.pyplot(fig4)

    # ------------------ INSIGHTS ------------------

    st.subheader("💡 Optimization Suggestions")

    avg_cpu = df["CPU Usage (%)"].mean()
    avg_power = df["Power (W)"].mean()

    if avg_cpu < 40 and avg_power > 20:
        st.warning("⚠️ High power usage with low CPU usage → Reduce CPU frequency")

    elif avg_cpu > 80:
        st.info("🚀 High workload detected → Use high performance mode")

    else:
        st.success("✅ System is operating efficiently")

    # ------------------ BEST POINT ------------------

    best = df.loc[df["Efficiency"].idxmax()]

    st.subheader("🏆 Best Efficiency Point")
    st.write(best)

    # ------------------ DOWNLOAD ------------------

    csv = df.to_csv(index=False)
    st.download_button("⬇️ Download Data as CSV", csv, "cpu_data.csv", "text/csv")