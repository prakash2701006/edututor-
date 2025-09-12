import streamlit as st
import time
import requests
from streamlit_oauth import OAuth2Component

# Page configuration
st.set_page_config(
    page_title="EduTutor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Google OAuth2 Config
GOOGLE_CLIENT_ID = "87466471269-3m8ffuq5omjjr8sh5u1566hmrouoddll.apps.googleusercontent.com"
GOOGLE_CLIENT_SECRET = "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"
REDIRECT_URI = "http://localhost:8501/"  # Matches Google Cloud Console
SCOPES = [
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
    "openid"
]


# Initialize OAuth2Component
oauth2 = OAuth2Component(
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
    authorize_endpoint="https://accounts.google.com/o/oauth2/auth",
    token_endpoint="https://oauth2.googleapis.com/token",
    refresh_token_endpoint="https://oauth2.googleapis.com/token",
    revoke_token_endpoint="https://accounts.google.com/o/oauth2/revoke",
)
def fetch_google_student_data_basic(token_info):
    """Fetch basic student data with minimal scopes"""
    access_token = token_info.get('access_token')
    if not access_token:
        return None
    
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    try:
        # Get basic profile only
        profile_response = requests.get(
            'https://www.googleapis.com/oauth2/v2/userinfo',
            headers=headers
        )
        
        if profile_response.status_code != 200:
            st.error(f"Profile fetch failed: {profile_response.status_code}")
            return None
        
        profile = profile_response.json()
        
        # Use sample courses since we can't access Classroom yet
        sample_courses = [
            {'name': 'Mathematics', 'instructor': 'Dr. Smith', 'progress': 85},
            {'name': 'Physics', 'instructor': 'Prof. Wilson', 'progress': 92},
            {'name': 'Chemistry', 'instructor': 'Dr. Brown', 'progress': 78},
            {'name': 'Biology', 'instructor': 'Ms. Davis', 'progress': 90},
            {'name': 'Computer Science', 'instructor': 'Mr. Johnson', 'progress': 95}
        ]
        
        # Sample activities
        recent_activities = [
            {'type': 'quiz', 'title': 'Completed Physics Quiz #5', 'time': '2 hours ago', 'icon': '📝'},
            {'type': 'course', 'title': 'Started new Chemistry module', 'time': '1 day ago', 'icon': '🧪'},
            {'type': 'achievement', 'title': 'Earned "Math Master" badge', 'time': '2 days ago', 'icon': '🏆'},
            {'type': 'quiz', 'title': 'Completed Biology Quiz #3', 'time': '3 days ago', 'icon': '📝'},
            {'type': 'course', 'title': 'Finished CS Programming unit', 'time': '1 week ago', 'icon': '💻'}
        ]
        
        return {
            'name': profile.get('name', 'Student'),
            'email': profile.get('email', 'student@example.com'),
            'student_id': f"STU{hash(profile.get('email', ''))%10000:04d}",
            'profile_picture': profile.get('picture', ''),
            'quizzes_attempted': 24,
            'courses_enrolled': len(sample_courses),
            'overall_percentage': 87.5,
            'courses': sample_courses,
            'recent_activities': recent_activities
        }
        
    except Exception as e:
        st.error(f"Error fetching Google data: {e}")
        return None

def get_fallback_data():
    """Fallback data"""
    return {
        'name': 'Student User',
        'email': 'student@example.com',
        'student_id': 'STU0001',
        'profile_picture': '',
        'quizzes_attempted': 12,
        'courses_enrolled': 3,
        'overall_percentage': 85.5,
        'courses': [
            {'name': 'Mathematics', 'instructor': 'Dr. Smith', 'progress': 85},
            {'name': 'Physics', 'instructor': 'Prof. Wilson', 'progress': 92}
        ],
        'recent_activities': [
            {'type': 'quiz', 'title': 'Completed Math Quiz #3', 'time': '1 hour ago', 'icon': '📝'}
        ]
    }
# CSS Styling (unchanged from your original code)
st.markdown("""
<style>
    /* Import Poppins font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Global styles with Poppins font */
    .stApp {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Navigation bar with subtitle */
    .navbar {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem 2rem;
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        z-index: 1000;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        text-align: center;
    }
    
    .navbar h1 {
        color: white;
        font-size: 1.8rem;
        font-weight: 600;
        margin: 0 0 0.3rem 0;
        letter-spacing: 0.5px;
    }
    
    .navbar p {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1rem;
        margin: 0;
        font-weight: 400;
    }
    
    /* Main content with top margin for navbar */
    .main-content {
        margin-top: 120px;
        padding: 2rem 1rem;
    }
    
    /* Role cards container */
    .cards-container {
        width: 50%;
        margin: auto;
        justify-content: start;
    }
    
    /* Role cards */
    .role-card {
        border: 2px solid #e5e7eb;
        border-radius: 16px;
        padding: 2.5rem 2rem;
        text-align: center;
        margin: 1rem 0;
        transition: all 0.3s ease;
        background: white;
        position: relative;
        overflow: hidden;
        max-width: 500px;
    }
    
    .role-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(102, 126, 234, 0.1), transparent);
        transition: left 0.5s ease;
    }
    
    .role-card:hover::before {
        left: 100%;
    }
    
    .role-card:hover {
        border-color: #667eea;
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.15);
    }
    
    .role-card h3 {
        font-size: 1.6rem;
        color: #1f2937;
        margin: 1rem 0 0.5rem 0;
        font-weight: 600;
    }
    
    .role-card p {
        color: #6b7280;
        margin-bottom: 2rem;
        line-height: 1.6;
        font-weight: 400;
    }
    
    /* Enhanced buttons with hover effects */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        max-width: 500px !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        position: relative !important;
        overflow: hidden !important;
        font-family: 'Poppins', sans-serif !important;
    }
    
    .stButton > button::before {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: -100% !important;
        width: 100% !important;
        height: 100% !important;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent) !important;
        transition: left 0.5s ease !important;
    }
    
    .stButton > button:hover::before {
        left: 100% !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02) !important;
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4) !important;
    }
    
    .stButton > button:active {
        transform: translateY(-1px) scale(1.01) !important;
    }
    
    /* Login container */
    .login-container {
        max-width: 360px;
        margin: 2rem auto;
        padding: 2rem 1.8rem;
        border: 1px solid #e5e7eb;
        border-radius: 20px;
        background: white;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        position: relative;
    }
    
    .login-header {
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .login-header h2 {
        font-size: 1.8rem;
        color: #1f2937;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }
    
    .login-header p {
        color: #6b7280;
        font-weight: 400;
    }
    
    /* Form inputs */
    .stTextInput > div > div > input {
        border: 2px solid #e5e7eb !important;
        border-radius: 10px !important;
        padding: 12px 16px !important;
        font-size: 15px !important;
        font-family: 'Poppins', sans-serif !important;
        transition: all 0.3s ease !important;
        background: #fafbfc !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
        background: white !important;
        transform: scale(1.02) !important;
    }
    
    .stTextInput > label {
        font-weight: 500 !important;
        color: #374151 !important;
        font-family: 'Poppins', sans-serif !important;
    }
    
    /* Google button */
    .google-btn {
        background: white;
        border: 2px solid #e5e7eb;
        border-radius: 10px;
        padding: 12px 16px;
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 10px;
        margin: 1rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
        font-family: 'Poppins', sans-serif;
        font-weight: 500;
        font-size: 15px;
        position: relative;
        overflow: hidden;
    }
    
    .google-btn::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(66, 133, 244, 0.1), transparent);
        transition: left 0.5s ease;
    }
    
    .google-btn:hover::before {
        left: 100%;
    }
    
    .google-btn:hover {
        border-color: #4285f4;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(66, 133, 244, 0.2);
    }
    
    /* Back button */
    .back-button {
        margin-bottom: 2rem;
    }
    
    .back-button .stButton > button {
        background: #f8fafc !important;
        color: #64748b !important;
        border: 2px solid #e2e8f0 !important;
        font-weight: 500 !important;
        width: auto !important;
        padding: 8px 16px !important;
    }
    
    .back-button .stButton > button:hover {
        background: #667eea !important;
        color: white !important;
        border-color: #667eea !important;
        transform: translateX(-5px) !important;
    }
    
    /* Divider */
    .divider {
        text-align: center;
        margin: 2rem 0;
        color: #9ca3af;
        position: relative;
        font-weight: 500;
    }
    
    .divider::before {
        content: '';
        position: absolute;
        top: 50%;
        left: 0;
        right: 0;
        height: 1px;
        background: #e5e7eb;
        z-index: 1;
    }
    
    .divider span {
        background: white;
        padding: 0 1.5rem;
        position: relative;
        z-index: 2;
    }
    
    /* Success message */
    .success-box {
        border: 2px solid #10b981;
        background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        margin: 2rem auto;
        max-width: 500px;
        animation: successPulse 0.6s ease-out;
        position: relative;
        overflow: hidden;
    }
    
    .success-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(16, 185, 129, 0.1), transparent);
        animation: shimmer 2s ease-in-out infinite;
    }
    
    @keyframes successPulse {
        0% { transform: scale(0.95); opacity: 0; }
        100% { transform: scale(1); opacity: 1; }
    }
    
    @keyframes shimmer {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    .success-box h3 {
        color: #059669;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }
    
    .success-box p {
        color: #065f46;
        margin: 0;
        font-weight: 400;
    }
    
    /* Register text */
    .register-text {
        text-align: center;
        margin-top: 2rem;
        padding: 1.5rem;
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }
    
    .register-text a {
        color: #667eea;
        text-decoration: none;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .register-text a:hover {
        color: #4f46e5;
        text-decoration: underline;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .cards-container {
            grid-template-columns: 1fr;
            gap: 2rem;
        }
        
        .navbar {
            padding: 1rem;
        }
        
        .navbar h1 {
            font-size: 1.5rem;
        }
        
        .navbar p {
            font-size: 0.9rem;
        }
        
        .main-content {
            margin-top: 100px;
        }
        
        .login-container {
            margin: 1rem;
            padding: 1.5rem 1.2rem;
        }
    }
    
    /* Remove default Streamlit margins */
    .block-container {
        padding: 0 !important;
        max-width: none !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'home'
if 'user_role' not in st.session_state:
    st.session_state.user_role = None
if 'login_success' not in st.session_state:
    st.session_state.login_success = False
if 'google_user' not in st.session_state:
    st.session_state.google_user = None

def go_to_login(role):
    st.session_state.current_page = 'login'
    st.session_state.user_role = role
    st.rerun()

def go_to_home():
    st.session_state.current_page = 'home'
    st.session_state.user_role = None
    st.session_state.login_success = False
    st.session_state.google_user = None
    st.rerun()

def simulate_login():
    with st.spinner('🔐 Signing you in...'):
        time.sleep(1.5)
    st.session_state.login_success = True
    st.rerun()

# Navigation bar with subtitle
st.markdown("""
<div class="navbar">
    <h1>🎓 EduTutor</h1>
    <p>Your AI-powered learning companion for personalized education</p>
</div>
""", unsafe_allow_html=True)

# Main content
st.markdown('<div class="main-content">', unsafe_allow_html=True)

# Main application
if st.session_state.current_page == 'home':
    st.markdown("""
    <div style="max-width: 800px; margin: 0 auto; display: flex; justify-content: center; width: 100%;">
    """, unsafe_allow_html=True)
    
    empty1, col1, col2, empty2 = st.columns([1, 2, 2, 1], gap="large")
    
    with col1:
        st.markdown("""
        <div class="role-card">
            <div style="font-size: 3.5rem; margin-bottom: 1rem;">👨‍🎓</div>
            <h3>Student Portal</h3>
            <p>Access your courses, assignments, and track your learning progress with AI assistance</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Enter Student Portal", key="student_btn", use_container_width=True):
            go_to_login('student')
    
    with col2:
        st.markdown("""
        <div class="role-card">
            <div style="font-size: 3.5rem; margin-bottom: 1rem;">👩‍🏫</div>
            <h3>Teacher Portal</h3>
            <p>Manage your classes, create assignments, and monitor student performance with AI insights</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Enter Teacher Portal", key="teacher_btn", use_container_width=True):
            go_to_login('teacher')
    
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.current_page == 'login' and not st.session_state.login_success:
    # Back button
    st.markdown('<div class="back-button">', unsafe_allow_html=True)
    if st.button("← Back to Home", key="back_btn"):
        go_to_home()
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Login container
    role_title = "Student" if st.session_state.user_role == 'student' else "Teacher"
    role_icon = "👨‍🎓" if st.session_state.user_role == 'student' else "👩‍🏫"
    
    left, center, right = st.columns([1, 2, 1])

    with center:
        st.markdown(f"""
        <div class="login-container">
            <div class="login-header">
                <div style="font-size: 3rem; margin-bottom: 1rem;">{role_icon}</div>
                <h2>{role_title} Login</h2>
                <p>Welcome back! Please sign in to your account</p>
            </div>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            email = st.text_input("Email Address", placeholder=f"Enter your {role_title.lower()} email")
            password = st.text_input("Password", type="password", placeholder="Enter your password")

            if st.session_state.user_role == 'student':
                remember = st.checkbox("Remember me")

            login_btn = st.form_submit_button(f"Sign In as {role_title}", use_container_width=True)

            if login_btn:
                if email and password:
                    simulate_login()
                else:
                    st.error("⚠️ Please enter both email and password")

        # Google login for students only
        if st.session_state.user_role == 'student':
            st.markdown('<div class="divider"><span>or continue with</span></div>', unsafe_allow_html=True)
            
            # Google OAuth2 button
            if not st.session_state.google_user:
                result = oauth2.authorize_button(
                    name="Continue with Google",
                    icon="https://www.google.com/favicon.ico",
                    redirect_uri=REDIRECT_URI,
                    scope=" ".join(SCOPES),
                    key="google_btn",
                    use_container_width=True,
                    extras_params={"access_type": "online"}
                )
                
                if result and "token" in result:
                    st.session_state.google_user = result["token"]
                    st.session_state.login_success = True
                    st.rerun()
            
            # Display Google user info if logged in
            if st.session_state.google_user:
                user_info = st.session_state.google_user
                st.success(f"🎉 Logged in as {user_info.get('email', 'profile')}")
        
        # Register link
        st.markdown("""
        <div class="register-text">
            <p>New to EduTutor? <a href="#" onclick="alert('Registration coming soon! 🚀')">Create a student account</a></p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.login_success:
    role_title = "Student" if st.session_state.user_role == 'student' else "Teacher"
    
    if st.session_state.user_role == 'student':
        if st.session_state.google_user:
            with st.spinner('🔄 Loading your profile...'):
                # Use basic data fetch function
                student_data = fetch_google_student_data_basic(st.session_state.google_user)
                
                if student_data:
                    st.session_state.student_data = student_data
                    st.success(f"✅ Welcome back, {student_data['name']}!")
                    time.sleep(1)
                else:
                    st.error("Failed to load profile data")
                    st.session_state.student_data = get_fallback_data()
        else:
            # Email/password login
            st.session_state.student_data = get_fallback_data()
        
        # Show dashboard
        import student_dashboard
        student_dashboard.main()
    else:
        role_icon = "👩‍🏫"
        user_email = st.session_state.google_user.get('email', 'Unknown') if st.session_state.google_user else "User"
        
        st.markdown(f"""
        <div class="success-box">
            <div style="font-size: 4rem; margin-bottom: 1rem;">{role_icon}</div>
            <h3>🎉 Welcome back!</h3>
            <p>Successfully logged in as {role_title} ({user_email})</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.info(f"🚀 Redirecting to {role_title} Dashboard... (Dashboard implementation coming next)")
        
        if st.button("🏠 Back to Home", use_container_width=True):
            go_to_home()

st.markdown('</div>', unsafe_allow_html=True)