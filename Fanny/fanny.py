import streamlit as st
import pandas as pd
import qrcode
from io import BytesIO
from datetime import datetime
import re
import base64

# Configure the page
st.set_page_config(
    page_title="Nexus Launch Event",
    page_icon="🚀",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for a professional, corporate look
st.markdown("""
<style>
    /* Main container */
    .main {
        padding: 0rem 1rem;
    }
    /* Card style */
    .card {
        background: #FFFFFF;
        border-radius: 16px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
        padding: 2rem 2rem;
        margin-bottom: 2rem;
        border: 1px solid #EAEAEA;
    }
    /* Headers */
    h1 {
        color: #1A2B4C;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    .subtitle {
        color: #4A5B6E;
        font-size: 1.1rem;
        margin-top: -0.5rem;
    }
    /* Buttons */
    .stButton button {
        background: #1A2B4C;
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 500;
        padding: 0.6rem 2rem;
        transition: 0.2s;
        width: 100%;
    }
    .stButton button:hover {
        background: #2C3E66;
        transform: scale(1.02);
        color: white;
    }
    /* Input fields */
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 1px solid #D1D9E6;
        padding: 0.6rem 1rem;
    }
    .stTextInput > div > div > input:focus {
        border-color: #1A2B4C;
        box-shadow: 0 0 0 2px rgba(26,43,76,0.2);
    }
    /* Success / info boxes */
    .stAlert {
        border-radius: 12px;
        padding: 1rem 1.5rem;
    }
    /* Footer */
    .footer {
        text-align: center;
        color: #8A9BAE;
        font-size: 0.85rem;
        margin-top: 2rem;
        padding-top: 1rem;
        border-top: 1px solid #EEF2F7;
    }
    /* QR code container */
    .qr-container {
        display: flex;
        justify-content: center;
        margin: 1rem 0;
    }
    /* Attendee table */
    .dataframe {
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid #EEF2F7;
    }
    .dataframe th {
        background: #F5F7FA;
        color: #1A2B4C;
        font-weight: 600;
    }
    /* Badge */
    .badge {
        background: #E8EDF5;
        color: #1A2B4C;
        border-radius: 50px;
        padding: 0.2rem 1rem;
        font-size: 0.8rem;
        font-weight: 500;
        display: inline-block;
    }
    .divider {
        margin: 1.5rem 0;
        border-top: 1px solid #EEF2F7;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for attendees if not present
if 'attendees' not in st.session_state:
    st.session_state.attendees = pd.DataFrame(columns=[
        'Full Name', 'Email', 'Company', 'Job Title', 'Phone', 'Registration Time'
    ])

if 'registered' not in st.session_state:
    st.session_state.registered = False

if 'show_qr' not in st.session_state:
    st.session_state.show_qr = False

# --- Helper functions ---
def validate_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None

def add_attendee(name, email, company, title, phone):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_entry = pd.DataFrame({
        'Full Name': [name],
        'Email': [email],
        'Company': [company],
        'Job Title': [title],
        'Phone': [phone],
        'Registration Time': [now]
    })
    st.session_state.attendees = pd.concat([st.session_state.attendees, new_entry], ignore_index=True)
    st.session_state.registered = True

def generate_qr_code(data):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=6,
        border=3,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#1A2B4C", back_color="white")
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

# --- App Layout ---
# Header
col1, col2 = st.columns([4, 1])
with col1:
    st.markdown("<h1>🚀 Nexus Launch</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle'>Exclusive Stakeholder Summit · 2026</p>", unsafe_allow_html=True)
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<span class='badge'>Invitation Only</span>", unsafe_allow_html=True)

st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

# --- QR Code Section ---
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    col_qr1, col_qr2 = st.columns([1, 1.5])
    
    with col_qr1:
        st.subheader("📱 Scan to Register")
        st.markdown("Use your device's camera to scan the QR code and access the registration page.")
        
        # Generate QR code pointing to the app's URL (in production, use actual deployed URL)
        # For local dev, we use the Streamlit sharing URL or localhost
        app_url = "https://kasmana-kas-nexus-attendance.streamlit.app/"  # placeholder – update to your deployed URL
        # If running locally, you can use: app_url = "http://localhost:8501"
        qr_img_b64 = generate_qr_code(app_url)
        st.markdown(
            f"""
            <div class='qr-container'>
                <img src="data:image/png;base64,{qr_img_b64}" width="180" height="180" style="border-radius:12px;">
            </div>
            """,
            unsafe_allow_html=True
        )
        st.caption("Scan to open the registration form on your mobile device.")
    
    with col_qr2:
        st.subheader("📋 Event Details")
        st.markdown("""
        **Date:** Sept 21, 2026  
        **Time:** 19:00 – 22:00  
        **Venue:** The Grand Hall, Sandton Convention Centre  
        **Dress Code:** Business Formal  

        Join us for the unveiling of our next-generation platform.  
        Networking, keynote sessions, and exclusive previews await.
        """)
        st.markdown("---")
        st.markdown("**Already registered?** Check in at the reception with your confirmation email.")
    
    st.markdown("</div>", unsafe_allow_html=True)

# --- Registration Form (sign-up) ---
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("✍️ Stakeholder Registration")

if st.session_state.registered:
    st.success("✅ You have successfully registered for the Nexus Launch Event!")
    st.balloons()
    st.markdown("""
    **Next steps:**  
    - A confirmation email will be sent to your inbox.  
    - Please arrive at the venue by 9:30 AM for check-in.  
    - Bring a government-issued ID for verification.
    """)
    if st.button("View All Attendees (Admin)"):
        st.session_state.show_qr = not st.session_state.show_qr
else:
    with st.form("registration_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            full_name = st.text_input("Full Name *", placeholder="e.g. Dr. Jane Mbeki")
            email = st.text_input("Email Address *", placeholder="jane.mbeki@example.com")
            company = st.text_input("Company / Organisation *", placeholder="Nexus Corporation")
        with col2:
            job_title = st.text_input("Job Title", placeholder="Chief Innovation Officer")
            phone = st.text_input("Phone Number", placeholder="+27 82 123 4567")
        
        # Captcha-like simple check (just for demo)
        agree = st.checkbox("I confirm that I am an invited stakeholder and agree to the event terms.")
        
        submitted = st.form_submit_button("Register for Event")
        
        if submitted:
            # Validation
            errors = []
            if not full_name.strip():
                errors.append("Full Name is required.")
            if not email.strip() or not validate_email(email):
                errors.append("A valid Email Address is required.")
            if not company.strip():
                errors.append("Company / Organisation is required.")
            if not agree:
                errors.append("You must confirm your invitation and agree to terms.")
            
            if errors:
                for err in errors:
                    st.error(err)
            else:
                add_attendee(full_name, email, company, job_title, phone)
                st.success("Registration successful! Welcome to Nexus Launch.")
                st.balloons()
                st.rerun()

st.markdown("</div>", unsafe_allow_html=True)

# --- Admin Section (show attendees) ---
with st.expander("📊 Admin Dashboard (Attendee List)"):
    if not st.session_state.attendees.empty:
        st.dataframe(st.session_state.attendees, use_container_width=True)
        csv = st.session_state.attendees.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Attendee List (CSV)",
            data=csv,
            file_name=f"nexus_attendees_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
        )
        st.caption(f"Total registered: {len(st.session_state.attendees)} stakeholders")
    else:
        st.info("No attendees registered yet. Share the QR code to start collecting sign-ups.")

# --- Footer ---
st.markdown("<div class='footer'>© 2026 Nexus Launch · All rights reserved. | Built with Streamlit</div>", unsafe_allow_html=True)

# --- Sidebar info (optional) ---
with st.sidebar:
    st.markdown("## 📌 Quick Info")
    st.markdown("""
    **Event:** Nexus Launch 2026  
    **Date:** 1 August 2026  
    **Venue:** Sandton Convention Centre  
    **Contact:** events@nexuscorp.com  
    """)
    st.markdown("---")
    if st.button("🔄 Reset Demo Data"):
        st.session_state.attendees = pd.DataFrame(columns=[
            'Full Name', 'Email', 'Company', 'Job Title', 'Phone', 'Registration Time'
        ])
        st.session_state.registered = False
        st.rerun()