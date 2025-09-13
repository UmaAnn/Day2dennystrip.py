import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="🍔 Lunch & Uber Split",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Streamlit dark theme CSS ---
st.markdown("""
    <style>
    /* Make background dark for entire app */
    .stApp {
        background-color: #121212;
        color: #ffffff;
    }
    .section {
        border-radius: 15px;
        padding: 20px;
        color: #ffffff;
        margin-bottom: 20px;
    }
    .lunch {
        background: linear-gradient(135deg, #ff6b6b, #f06595);
    }
    .uber {
        background: linear-gradient(135deg, #1dd1a1, #10ac84);
    }
    .total {
        background: linear-gradient(135deg, #54a0ff, #5f27cd);
    }
    .label {
        font-weight: bold;
        font-size: 18px;
    }
    /* Make input boxes darker */
    div.stNumberInput > label, div.stSlider > label {
        color: #ffffff;
    }
    input, .stSlider > div {
        background-color: #1e1e1e !important;
        color: #ffffff !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("<h1 style='color:#ffd700; text-align:center'>🍔 Lunch & Uber Split Calculator 🚗</h1>", unsafe_allow_html=True)

num_friends = 5

# --- Layout Columns ---
col1, col2, col3 = st.columns(3)

# --- Lunch Column ---
with col1:
    st.markdown('<div class="section lunch">', unsafe_allow_html=True)
    st.markdown('**🍽 Lunch at Denny\'s**', unsafe_allow_html=True)
    lunch_total = st.number_input("Lunch Bill ($)", min_value=0.0, value=100.0, step=1.0, key="lunch")
    tip_percent = st.slider("Tip (%)", min_value=0, max_value=30, value=15, step=1, key="tip")
    tip_amount = lunch_total * tip_percent / 100
    lunch_total_with_tip = lunch_total + tip_amount
    lunch_per_person = lunch_total_with_tip / num_friends
    st.markdown(f"<span class='label'>Total w/ tip:</span> ${lunch_total_with_tip:.2f}", unsafe_allow_html=True)
    st.markdown(f"<span class='label'>Per person:</span> ${lunch_per_person:.2f}", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- Uber Column ---
with col2:
    st.markdown('<div class="section uber">', unsafe_allow_html=True)
    st.markdown('**🚗 Uber Ride Home**', unsafe_allow_html=True)
    uber_rate_per_mile = st.number_input("Rate per mile ($)", min_value=0.0, value=2.0, step=0.1, key="uber_rate")
    distance_miles = st.number_input("Distance (miles)", min_value=0.0, value=15.0, step=0.1, key="distance")
    uber_total = uber_rate_per_mile * distance_miles
    uber_per_person = uber_total / num_friends
    st.markdown(f"<span class='label'>Total fare:</span> ${uber_total:.2f}", unsafe_allow_html=True)
    st.markdown(f"<span class='label'>Per person:</span> ${uber_per_person:.2f}", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- Grand Total Column ---
with col3:
    st.markdown('<div class="section total">', unsafe_allow_html=True)
    st.markdown('**💰 Grand Total Per Person**', unsafe_allow_html=True)
    grand_total_per_person = lunch_per_person + uber_per_person
    st.markdown(f"<span class='label'>Total:</span> ${grand_total_per_person:.2f}", unsafe_allow_html=True)
    st.balloons()
    st.markdown('</div>', unsafe_allow_html=True)
