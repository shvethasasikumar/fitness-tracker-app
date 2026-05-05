import streamlit as st

st.set_page_config(page_title="Fitness Tracker", page_icon="💪")

st.title("💪 Titan Fitness Dashboard")
st.write("Track your daily health metrics and goals!")

# Sidebar Input
st.sidebar.header("User Settings")
user_name = st.sidebar.text_input("Name", "Alex Smith")
daily_goal = st.sidebar.number_input("Step Goal", min_value=1000, value=10000)

# Main Inputs
col1, col2 = st.columns(2)
with col1:
    steps = st.number_input("Steps Taken Today", min_value=0, value=5000)
with col2:
    water = st.slider("Liters of Water", 0.0, 5.0, 2.0)

# Progress Logic
progress = steps / daily_goal
percent = int(progress * 100)

st.divider()
st.subheader(f"Progress Report for {user_name}")

# Metrics
st.metric(label="Step Progress", value=f"{steps} / {daily_goal}", delta=f"{percent}%")

if steps >= daily_goal:
    st.success("🔥 Goal Smashed! You are a Titan!")
    st.balloons()
else:
    st.warning(f"You are {daily_goal - steps} steps away from your goal. Keep moving!")

# Health Tips Section
with st.expander("See Today's Health Tip"):
    st.write("Remember to stand up and stretch every 30 minutes while coding!")