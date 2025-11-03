import streamlit as st
import math
import matplotlib.pyplot as plt

st.set_page_config(page_title="Resultant Force Calculator", page_icon="⚙️", layout="wide")

# Title and description
st.title("⚙️ Resultant Force Calculator")
st.markdown("### Law of Parallelogram and Law of Polygon (with Graphical Verification)")
st.write("Calculate and verify the resultant of forces using analytical and graphical methods.")

st.sidebar.header("Select Mode")
mode = st.sidebar.radio("Choose Calculation Method:", ["Parallelogram Law", "Polygon Law"])

# --- Parallelogram Law ---
if mode == "Parallelogram Law":
    st.subheader("🟩 Law of Parallelogram (Two Forces)")

    col1, col2, col3 = st.columns(3)
    with col1:
        F1 = st.number_input("Enter Force F₁ (N)", value=12.0)
    with col2:
        F2 = st.number_input("Enter Force F₂ (N)", value=8.0)
    with col3:
        theta = st.number_input("Enter Angle between Forces θ (°)", value=60.0)

    # Analytic Calculations
    R = math.sqrt(F1**2 + F2**2 + 2*F1*F2*math.cos(math.radians(theta)))
    alpha = math.degrees(math.atan2(F2*math.sin(math.radians(theta)), F1 + F2*math.cos(math.radians(theta))))

    st.success(f"**Resultant (R):** {R:.2f} N")
    st.info(f"**Direction (α):** {alpha:.2f}° from F₁")

    # Graphical Verification
    st.subheader("📊 Graphical Verification")

    # Vector components
    F1x, F1y = F1, 0
    F2x = F2 * math.cos(math.radians(theta))
    F2y = F2 * math.sin(math.radians(theta))
    Rx = F1x + F2x
    Ry = F1y + F2y

    # Plot
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.quiver(0, 0, F1x, F1y, angles='xy', scale_units='xy', scale=1, color='b', label='F₁')
    ax.quiver(0, 0, F2x, F2y, angles='xy', scale_units='xy', scale=1, color='g', label='F₂')
    ax.quiver(0, 0, Rx, Ry, angles='xy', scale_units='xy', scale=1, color='r', label='Resultant R')

    ax.set_xlim(0, max(F1x + F2x, Rx) + 2)
    ax.set_ylim(0, max(F1y + F2y, Ry) + 2)
    ax.set_aspect('equal')
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.legend()
    st.pyplot(fig)

    st.caption("Graph shows both forces and the resultant vector (red) verifying the parallelogram law.")

# --- Polygon Law ---
elif mode == "Polygon Law":
    st.subheader("🟨 Law of Polygon (Multiple Forces)")
    st.write("Enter the forces and their respective angles (in degrees):")

    n = st.number_input("How many forces?", min_value=2, max_value=10, value=3)

    forces, angles = [], []
    for i in range(int(n)):
        col1, col2 = st.columns(2)
        with col1:
            f = st.number_input(f"Force F{i+1} (N)", value=10.0 if i==0 else 15.0)
        with col2:
            a = st.number_input(f"Angle θ{i+1} (°)", value=i*60.0)
        forces.append(f)
        angles.append(a)

    # Resultant calculation
    Rx = sum(f * math.cos(math.radians(a)) for f, a in zip(forces, angles))
    Ry = sum(f * math.sin(math.radians(a)) for f, a in zip(forces, angles))
    R = math.sqrt(Rx**2 + Ry**2)
    theta_R = math.degrees(math.atan2(Ry, Rx))

    st.success(f"**Resultant (R):** {R:.2f} N")
    st.info(f"**Direction (θ):** {theta_R:.2f}°")

    # Plot Polygon
    st.subheader("📊 Graphical Verification")
    x, y = [0], [0]
    for f, a in zip(forces, angles):
        x.append(x[-1] + f * math.cos(math.radians(a)))
        y.append(y[-1] + f * math.sin(math.radians(a)))

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(x, y, '-o', color='blue')
    ax.plot([0, x[-1]], [0, y[-1]], 'r--', label='Resultant R')
    ax.set_aspect('equal')
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.legend()
    st.pyplot(fig)

    st.caption("The closing side of the polygon (red dashed line) represents the resultant force.")

st.sidebar.markdown("---")
st.sidebar.info("Developed by Mechanical Engineering Student 💻")
