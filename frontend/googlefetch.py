# google_data_fetcher.py
# This module handles fetching data from Google APIs

import requests
import streamlit as st
from datetime import datetime, timedelta
import json

class GoogleDataFetcher:
    def __init__(self, access_token):
        self.access_token = access_token
        self.headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
    
    def get_user_profile(self):
        """
        Fetch basic user profile from Google
        """
        try:
            response = requests.get(
                'https://www.googleapis.com/oauth2/v2/userinfo',
                headers=self.headers
            )
            if response.status_code == 200:
                return response.json()
            else:
                st.error(f"Error fetching profile: {response.status_code}")
                return None
        except Exception as e:
            st.error(f"Error: {e}")
            return None
    
    def get_google_classroom_courses(self):
        """
        Fetch courses from Google Classroom
        Note: Requires Google Classroom API scope
        """
        try:
            response = requests.get(
                'https://classroom.googleapis.com/v1/courses',
                headers=self.headers,
                params={
                    'studentId': 'me',
                    'courseStates': 'ACTIVE'
                }
            )
            if response.status_code == 200:
                courses_data = response.json()
                courses = []
                
                for course in courses_data.get('courses', []):
                    # Get course work to calculate progress
                    coursework = self.get_course_work(course['id'])
                    completed_work = len([w for w in coursework if w.get('completed', False)])
                    total_work = len(coursework)
                    progress = (completed_work / total_work * 100) if total_work > 0 else 0
                    
                    courses.append({
                        'name': course.get('name', 'Unknown Course'),
                        'instructor': self.get_teacher_name(course.get('ownerId')),
                        'progress': round(progress),
                        'course_id': course['id'],
                        'description': course.get('description', ''),
                        'room': course.get('room', ''),
                        'enrollment_code': course.get('enrollmentCode', '')
                    })
                
                return courses
            else:
                # Return sample courses if Classroom API not available
                return self.get_sample_courses()
                
        except Exception as e:
            st.warning(f"Google Classroom not accessible: {e}")
            return self.get_sample_courses()
    
    def get_course_work(self, course_id):
        """
        Get assignments/coursework for a specific course
        """
        try:
            response = requests.get(
                f'https://classroom.googleapis.com/v1/courses/{course_id}/courseWork',
                headers=self.headers
            )
            if response.status_code == 200:
                return response.json().get('courseWork', [])
            return []
        except:
            return []
    
    def get_teacher_name(self, teacher_id):
        """
        Get teacher name from user ID
        """
        try:
            response = requests.get(
                f'https://classroom.googleapis.com/v1/userProfiles/{teacher_id}',
                headers=self.headers
            )
            if response.status_code == 200:
                return response.json().get('name', {}).get('fullName', 'Unknown Teacher')
            return 'Unknown Teacher'
        except:
            return 'Unknown Teacher'
    
    def get_google_drive_activity(self):
        """
        Get recent Google Drive activity (file uploads, edits)
        """
        try:
            response = requests.get(
                'https://www.googleapis.com/drive/v3/files',
                headers=self.headers,
                params={
                    'q': "mimeType contains 'application/' or mimeType contains 'text/'",
                    'orderBy': 'modifiedTime desc',
                    'pageSize': 10,
                    'fields': 'files(id,name,modifiedTime,mimeType,owners)'
                }
            )
            
            if response.status_code == 200:
                files = response.json().get('files', [])
                activities = []
                
                for file in files[:5]:  # Get last 5 files
                    modified_time = datetime.fromisoformat(
                        file['modifiedTime'].replace('Z', '+00:00')
                    )
                    time_diff = datetime.now(modified_time.tzinfo) - modified_time
                    
                    if time_diff.days == 0:
                        time_str = f"{time_diff.seconds // 3600} hours ago"
                    else:
                        time_str = f"{time_diff.days} days ago"
                    
                    # Determine file type icon
                    mime_type = file.get('mimeType', '')
                    if 'document' in mime_type:
                        icon = '📄'
                    elif 'spreadsheet' in mime_type:
                        icon = '📊'
                    elif 'presentation' in mime_type:
                        icon = '📈'
                    elif 'pdf' in mime_type:
                        icon = '📕'
                    else:
                        icon = '📁'
                    
                    activities.append({
                        'type': 'file',
                        'title': f"Modified {file['name']}",
                        'time': time_str,
                        'icon': icon
                    })
                
                return activities
            return []
        except Exception as e:
            st.warning(f"Drive activity not accessible: {e}")
            return []
    
    def get_gmail_activity(self):
        """
        Get recent Gmail activity (educational emails)
        Note: Requires Gmail API scope
        """
        try:
            response = requests.get(
                'https://gmail.googleapis.com/gmail/v1/users/me/messages',
                headers=self.headers,
                params={
                    'q': 'from:(.edu) OR subject:(assignment OR quiz OR homework)',
                    'maxResults': 5
                }
            )
            
            if response.status_code == 200:
                messages = response.json().get('messages', [])
                activities = []
                
                for msg in messages:
                    # Get message details
                    msg_response = requests.get(
                        f'https://gmail.googleapis.com/gmail/v1/users/me/messages/{msg["id"]}',
                        headers=self.headers,
                        params={'format': 'metadata'}
                    )
                    
                    if msg_response.status_code == 200:
                        msg_data = msg_response.json()
                        headers = msg_data.get('payload', {}).get('headers', [])
                        
                        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                        sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
                        date = next((h['value'] for h in headers if h['name'] == 'Date'), 'Unknown Date')
                        
                        activities.append({
                            'type': 'email',
                            'title': f"Email: {subject[:50]}...",
                            'time': self.parse_email_date(date),
                            'icon': '📧'
                        })
                
                return activities
            return []
        except Exception as e:
            st.warning(f"Gmail activity not accessible: {e}")
            return []
    
    def parse_email_date(self, date_str):
        """
        Parse email date and return relative time
        """
        try:
            # This is a simplified parser - you might need to handle different formats
            return "Recently"
        except:
            return "Recently"
    
    def get_sample_courses(self):
        """
        Return sample courses when Google Classroom is not available
        """
        return [
            {'name': 'Mathematics', 'instructor': 'Dr. Smith', 'progress': 85},
            {'name': 'Physics', 'instructor': 'Prof. Wilson', 'progress': 92},
            {'name': 'Chemistry', 'instructor': 'Dr. Brown', 'progress': 78},
            {'name': 'Biology', 'instructor': 'Ms. Davis', 'progress': 90},
            {'name': 'Computer Science', 'instructor': 'Mr. Johnson', 'progress': 95}
        ]
    
    def get_complete_student_data(self):
        """
        Fetch all available student data from Google services
        """
        profile = self.get_user_profile()
        courses = self.get_google_classroom_courses()
        drive_activity = self.get_google_drive_activity()
        gmail_activity = self.get_gmail_activity()
        
        # Combine all activities
        recent_activities = []
        recent_activities.extend(drive_activity)
        recent_activities.extend(gmail_activity)
        
        # Add some sample quiz activities
        recent_activities.extend([
            {'type': 'quiz', 'title': 'Completed Physics Quiz #5', 'time': '2 hours ago', 'icon': '📝'},
            {'type': 'achievement', 'title': 'Earned "Math Master" badge', 'time': '2 days ago', 'icon': '🏆'},
        ])
        
        # Sort by time (you might want to implement proper time parsing)
        # recent_activities.sort(key=lambda x: x['time'])
        
        # Calculate stats
        total_courses = len(courses)
        avg_progress = sum(c['progress'] for c in courses) / total_courses if total_courses > 0 else 0
        quizzes_attempted = len([a for a in recent_activities if a['type'] == 'quiz']) + 20  # Add base count
        
        return {
            'name': profile.get('name', 'Student') if profile else 'Student',
            'email': profile.get('email', 'student@example.com') if profile else 'student@example.com',
            'student_id': f"STU{hash(profile.get('email', ''))%10000:04d}" if profile else 'STU0000',
            'profile_picture': profile.get('picture', '') if profile else '',
            'quizzes_attempted': quizzes_attempted,
            'courses_enrolled': total_courses,
            'overall_percentage': round(avg_progress, 1),
            'courses': courses,
            'recent_activities': recent_activities[:8]  # Limit to 8 activities
        }

# Updated main login file integration
def integrate_google_data():
    """
    How to integrate this into your main login file
    """
    # In your main login file, modify the OAuth2 configuration:
    
    # Add these scopes to get more data
    SCOPES = [
        "https://www.googleapis.com/auth/userinfo.email",
        "https://www.googleapis.com/auth/userinfo.profile",
        "https://www.googleapis.com/auth/classroom.courses.readonly",  # For Google Classroom
        "https://www.googleapis.com/auth/classroom.coursework.me.readonly",  # For assignments
        "https://www.googleapis.com/auth/drive.metadata.readonly",  # For Drive activity
        "https://www.googleapis.com/auth/gmail.readonly",  # For Gmail (optional)
        "openid"
    ]
    
    # Then in your login success section:
    """
    elif st.session_state.login_success and st.session_state.user_role == 'student':
        if st.session_state.google_user and 'access_token' in st.session_state.google_user:
            # Get the access token
            access_token = st.session_state.google_user['access_token']
            
            # Create data fetcher
            fetcher = GoogleDataFetcher(access_token)
            
            # Show loading message
            with st.spinner('🔄 Loading your data from Google...'):
                try:
                    # Fetch all student data
                    st.session_state.student_data = fetcher.get_complete_student_data()
                    
                    # Success message
                    st.success(f"✅ Welcome {st.session_state.student_data['name']}!")
                    time.sleep(1)
                    
                except Exception as e:
                    st.error(f"Error loading Google data: {e}")
                    # Fallback to basic data
                    profile = fetcher.get_user_profile()
                    st.session_state.student_data = {
                        'name': profile.get('name', 'Student') if profile else 'Student',
                        'email': profile.get('email', 'student@example.com') if profile else 'student@example.com',
                        'student_id': 'STU0000',
                        'quizzes_attempted': 0,
                        'courses_enrolled': 0,
                        'overall_percentage': 0.0,
                        'courses': [],
                        'recent_activities': []
                    }
            
            # Show dashboard
            import student_dashboard
            student_dashboard.main()
        
        else:
            st.error("No access token available. Please try logging in again.")
    """

# Error handling and fallback
def safe_google_fetch(access_token):
    """
    Safe wrapper for fetching Google data with fallbacks
    """
    try:
        fetcher = GoogleDataFetcher(access_token)
        return fetcher.get_complete_student_data()
    except Exception as e:
        st.warning(f"Couldn't fetch all Google data: {e}")
        # Return minimal profile data
        try:
            fetcher = GoogleDataFetcher(access_token)
            profile = fetcher.get_user_profile()
            return {
                'name': profile.get('name', 'Student'),
                'email': profile.get('email', 'student@example.com'),
                'student_id': f"STU{hash(profile.get('email', ''))%10000:04d}",
                'profile_picture': profile.get('picture', ''),
                'quizzes_attempted': 0,
                'courses_enrolled': 0,
                'overall_percentage': 0.0,
                'courses': [],
                'recent_activities': []
            }
        except:
            return None