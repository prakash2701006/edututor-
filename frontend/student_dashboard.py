import streamlit as st
import time
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="EduTutor - Student Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Styling - matching your login page design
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
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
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
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .navbar-left h1 {
        color: white;
        font-size: 1.8rem;
        font-weight: 600;
        margin: 0;
        letter-spacing: 0.5px;
    }
    
    .navbar-right {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .user-info {
        color: rgba(255, 255, 255, 0.9);
        font-size: 0.9rem;
        text-align: right;
    }
    
    .user-info strong {
        color: white;
        font-weight: 600;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: white !important;
        border-right: 1px solid #e5e7eb;
    }
    
    [data-testid="stSidebarNav"] {
        background: white !important;
    }
    
    /* Sidebar toggle button */
    button[kind="header"] {
        background: none !important;
        color: #1f2937 !important;
    }
    
    section[data-testid="stSidebar"] > div {
        background: white !important;
        padding: 2rem 1rem;
    }
    
    section[data-testid="stSidebar"] {
        width: 250px !important;
        background: white;
    }
    
    /* Main content with top margin for navbar */
    .main-content {
        margin-top: 100px;
        padding: 2rem 1rem;
    }
    
    /* Dashboard cards */
    .dashboard-card {
        background: white;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #e5e7eb;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
        margin-bottom: 1.5rem;
    }
    
    .dashboard-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(102, 126, 234, 0.05), transparent);
        transition: left 0.5s ease;
    }
    
    .dashboard-card:hover::before {
        left: 100%;
    }
    
    .dashboard-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 35px rgba(102, 126, 234, 0.15);
        border-color: #667eea;
    }
    
    /* Stats cards */
    .stats-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
    }
    
    .stats-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
        transition: left 0.5s ease;
    }
    
    .stats-card:hover::before {
        left: 100%;
    }
    
    .stats-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.3);
    }
    
    .stats-number {
        font-size: 3rem;
        font-weight: 700;
        margin: 1rem 0 0.5rem 0;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
    }
    
    .stats-label {
        font-size: 1.1rem;
        font-weight: 500;
        opacity: 0.9;
        margin: 0;
    }
    
    .stats-icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* Profile card styling */
    .profile-card {
        background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
        border: 2px solid #10b981;
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }
    
    .profile-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(16, 185, 129, 0.1), transparent);
        animation: profileShimmer 3s ease-in-out infinite;
    }
    
    @keyframes profileShimmer {
        0%, 100% { left: -100%; }
        50% { left: 100%; }
    }
    
    .profile-avatar {
        width: 80px;
        height: 80px;
        border-radius: 50%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        margin: 0 auto 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        color: white;
        font-weight: 600;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
    }
    
    .profile-name {
        font-size: 1.5rem;
        font-weight: 600;
        color: #065f46;
        margin: 0.5rem 0;
    }
    
    .profile-email {
        color: #059669;
        font-weight: 500;
        margin: 0;
    }
    
    /* Course card styling */
    .course-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }
    
    .course-card:hover {
        transform: translateX(5px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.15);
    }
    
    .course-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #1f2937;
        margin: 0 0 0.5rem 0;
    }
    
    .course-instructor {
        color: #6b7280;
        font-size: 0.9rem;
        margin: 0 0 1rem 0;
    }
    
    .progress-bar {
        background: #e5e7eb;
        border-radius: 10px;
        height: 8px;
        overflow: hidden;
        margin-bottom: 0.5rem;
    }
    
    .progress-fill {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        height: 100%;
        border-radius: 10px;
        transition: width 0.8s ease;
    }
    
    .progress-text {
        font-size: 0.8rem;
        color: #6b7280;
        text-align: right;
        margin: 0;
    }
    
    /* Recent activity styling */
    .activity-item {
        display: flex;
        align-items: center;
        padding: 1rem;
        border-radius: 10px;
        background: #f8fafc;
        margin-bottom: 0.8rem;
        transition: all 0.3s ease;
    }
    
    .activity-item:hover {
        background: #f1f5f9;
        transform: translateX(5px);
    }
    
    .activity-icon {
        font-size: 1.5rem;
        margin-right: 1rem;
        width: 40px;
        text-align: center;
    }
    
    .activity-content {
        flex: 1;
    }
    
    .activity-title {
        font-weight: 500;
        color: #1f2937;
        margin: 0 0 0.2rem 0;
        font-size: 0.95rem;
    }
    
    .activity-time {
        color: #6b7280;
        font-size: 0.8rem;
        margin: 0;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        font-family: 'Poppins', sans-serif !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02) !important;
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4) !important;
    }
    
    /* Sidebar button styling */
    .sidebar-button {
        width: 100%;
        padding: 1rem;
        margin: 0.5rem 0;
        border: none;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        font-family: 'Poppins', sans-serif;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 15px;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .sidebar-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .navbar {
            padding: 1rem;
            flex-direction: column;
            text-align: center;
        }
        
        .navbar-right {
            margin-top: 0.5rem;
        }
        
        .main-content {
            margin-top: 120px;
            padding: 1rem;
        }
    }
    
    /* Remove default Streamlit margins */
    .block-container {
        padding: 1rem !important;
        max-width: none !important;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Initialize session state with sample data
    if 'student_data' not in st.session_state:
        st.session_state.student_data = {
            'name': 'Alex Johnson',
            'email': 'alex.johnson@student.edu',
            'student_id': 'STU2024001',
            'quizzes_attempted': 24,
            'courses_enrolled': 5,
            'overall_percentage': 87.5,
            'courses': [
                {'name': 'Mathematics', 'instructor': 'Dr. Smith', 'progress': 85},
                {'name': 'Physics', 'instructor': 'Prof. Wilson', 'progress': 92},
                {'name': 'Chemistry', 'instructor': 'Dr. Brown', 'progress': 78},
                {'name': 'Biology', 'instructor': 'Ms. Davis', 'progress': 90},
                {'name': 'Computer Science', 'instructor': 'Mr. Johnson', 'progress': 95}
            ],
            'recent_activities': [
                {'type': 'quiz', 'title': 'Completed Physics Quiz #5', 'time': '2 hours ago', 'icon': '📝'},
                {'type': 'course', 'title': 'Started new Chemistry module', 'time': '1 day ago', 'icon': '🧪'},
                {'type': 'achievement', 'title': 'Earned "Math Master" badge', 'time': '2 days ago', 'icon': '🏆'},
                {'type': 'quiz', 'title': 'Completed Biology Quiz #3', 'time': '3 days ago', 'icon': '📝'},
                {'type': 'course', 'title': 'Finished CS Programming unit', 'time': '1 week ago', 'icon': '💻'}
            ]
        }
    
    # Get user data (from Google OAuth or session state)
    student = st.session_state.student_data
    
    # Navigation bar
    st.markdown(f"""
    <div class="navbar">
        <div class="navbar-left">
            <h1>🎓 EduTutor Dashboard</h1>
        </div>
        <div class="navbar-right">
            <div class="user-info">
                <strong>Welcome back, {student['name'].split()[0]}!</strong><br>
                <span>{student['email']}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        # Add padding and styling to sidebar
        st.markdown("""
            <style>
                section[data-testid="stSidebar"] > div {
                    padding: 2rem 1rem;
                    background: white;
                }
                .sidebar-content {
                    padding: 1rem 0;
                }
            </style>
        """, unsafe_allow_html=True)
        
        # User profile in sidebar
        st.markdown(f"""
            <div style="text-align: center; margin-bottom: 2rem;">
                <div style="width: 80px; height: 80px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                     border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; 
                     color: white; font-size: 2rem; font-weight: 600; margin-bottom: 1rem;">
                    {student['name'][0]}
                </div>
                <h3 style="color: #1f2937; margin: 0; font-size: 1.2rem;">{student['name']}</h3>
                <p style="color: #6b7280; margin: 0.5rem 0 0 0; font-size: 0.9rem;">Student</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📚 Quick Actions")
        
        # Navigation buttons with custom styling
        if st.button("📝 Take Quiz", key="take_quiz", use_container_width=True):
            st.switch_page("take_quiz.py")
        
        if st.button("📊 Quiz History", key="quiz_history", use_container_width=True):
            st.info("📈 Quiz history page coming soon!")
        
        st.markdown("---")
        
        if st.button("🚪 Logout", key="logout", use_container_width=True):
            # Clear all session state
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.success("👋 Logged out successfully!")
            time.sleep(1)
            st.switch_page("login.py")
    
    # Main content
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    
    # Profile section
    st.markdown(f"""
    <div class="profile-card">
        <div class="profile-avatar">{student['name'][0]}</div>
        <div class="profile-name">{student['name']}</div>
        <div class="profile-email">{student['email']}</div>
        <p style="color: #059669; margin: 0.5rem 0 0 0; font-weight: 500;">Student ID: {student['student_id']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats overview
    col1, col2, col3 = st.columns(3, gap="large")
    
    with col1:
        st.markdown(f"""
        <div class="stats-card">
            <div class="stats-icon">📝</div>
            <div class="stats-number">{student['quizzes_attempted']}</div>
            <div class="stats-label">Quizzes Completed</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stats-card">
            <div class="stats-icon">📊</div>
            <div class="stats-number">{student['overall_percentage']:.1f}%</div>
            <div class="stats-label">Average Score</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stats-card">
            <div class="stats-icon">🏆</div>
            <div class="stats-number">5</div>
            <div class="stats-label">Study Streak</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()