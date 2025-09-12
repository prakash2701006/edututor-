import streamlit as st

# Page configuration
st.set_page_config(
    page_title="EduTutor - Take Quiz",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Styling (consistent with dashboard.py)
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
    
    /* Navigation bar */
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
    
    /* Responsive design */
    @media (max-width: 768px) {
        .navbar {
            padding: 1rem;
            flex-direction: column;
            text-align: center;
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
    # Retrieve student data from session state
    if 'student_data' not in st.session_state:
        st.error("No student data found. Please log in again.")
        if st.button("Back to Login"):
            st.switch_page("login.py")
        return
    
    student = st.session_state.student_data
    
    # Navigation bar
    st.markdown("""
    <div class="navbar">
        <div class="navbar-left">
            <h1>📝 Take Quiz</h1>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Main content
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    
    # Take Quiz section
    st.markdown("""
    <div class="dashboard-card">
        <h2 style="color: #1f2937; margin-bottom: 1.5rem; font-weight: 600; font-size: 1.5rem;">📝 Take Quiz</h2>
    """, unsafe_allow_html=True)
    
    subjects = [course['name'] for course in student['courses']]
    subject = st.selectbox("Select Subject", subjects)
    
    difficulties = ["Easy", "Medium", "Hard"]
    difficulty = st.selectbox("Select Difficulty", difficulties)
    
    if st.button("Start Quiz"):
        # Simulate backend AI call (replace with actual API call to xAI or other AI service)
        # For example: 
        # prompt = f"Generate a 5-question quiz for {subject} at {difficulty} level, with multiple choices."
        # response = call_ai_api(prompt)  # See https://x.ai/api for xAI API details
        # quiz = response['quiz']
        
        # Mock response for now
        quiz = f"""
        **Quiz for {subject} - {difficulty} Level**
        
        1. Question one? 
           a) Option A
           b) Option B
           c) Option C
           d) Option D
        
        2. Question two?
           a) Option A
           b) Option B
           c) Option C
           d) Option D
        
        (AI-generated quiz with 5 questions would appear here in production)
        """
        st.markdown(quiz)
    
    if st.button("Back to Dashboard"):
        st.switch_page("dashboard.py")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()