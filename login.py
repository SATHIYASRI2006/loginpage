import streamlit as st

st.set_page_config(page_title="Login", page_icon="🔐", layout="wide")

st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

if "forgot" not in st.session_state:
    st.session_state.forgot = False
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "user_email" not in st.session_state:
    st.session_state.user_email = None

st.markdown("""
<style>

/* Full screen background - Changed to white */
.stApp {
    background: white;
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
}

/* Title - Changed to dark color for white background */
.login-title {
    text-align: center;
    font-size: 28px;
    font-weight: 600;
    color: #333333;
    margin-bottom: 25px;
}

/* Input fields */
.stTextInput>div>div>input {
    border-radius: 8px;
    padding: 10px;
    border: 1px solid #e0e0e0;
}

/* Main button */
.stButton>button {
    width: 100%;
    background-color: #667eea;
    color: white;
    border-radius: 8px;
    padding: 10px;
    font-weight: 600;
    border: none;
}

.stButton>button:hover {
    background-color: #764ba2;
}

/* Forgot password link styling - Left aligned */
.forgot-link {
    text-align: left;
    margin-top: 5px;
    margin-bottom: 15px;
}

.forgot-link button {
    background: none !important;
    border: none !important;
    color: #667eea !important;
    padding: 0 !important;
    font-size: 14px !important;
    text-decoration: none !important;
    box-shadow: none !important;
    width: auto !important;
}

.forgot-link button:hover {
    text-decoration: underline !important;
    color: #764ba2 !important;
    background: none !important;
}

/* Sign In button container - Right aligned */
.signin-container {
    text-align: right;
    margin-top: 5px;
    margin-bottom: 15px;
}

.signin-container .stButton>button {
    width: auto !important;
    min-width: 100px;
    background-color: #667eea;
    color: white;
}

/* Divider */
.divider {
    text-align: center;
    margin: 20px 0;
    color: #666666;
}

/* Social Buttons */
.social-btn {
    background: #f5f5f5;
    padding: 8px;
    border-radius: 8px;
    text-align: center;
    margin-bottom: 8px;
    cursor: pointer;
    font-weight: 500;
    color: #333333;
    border: 1px solid #e0e0e0;
}

.social-btn:hover {
    background: #e8e8e8;
}

/* Success/Error message styling */
.stAlert {
    border-radius: 8px;
}

/* Dashboard styling */
.dashboard-title {
    text-align: center;
    font-size: 32px;
    font-weight: 700;
    color: #333333;
    margin-bottom: 30px;
}

.welcome-message {
    text-align: center;
    font-size: 18px;
    color: #666666;
    margin-bottom: 30px;
}

.dashboard-card {
    background-color: #f9f9f9;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #e0e0e0;
    margin-bottom: 20px;
}

.dashboard-stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin: 30px 0;
}

.stat-box {
    background: white;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #e0e0e0;
    text-align: center;
}

.stat-number {
    font-size: 28px;
    font-weight: 700;
    color: #667eea;
}

.stat-label {
    color: #666666;
    margin-top: 5px;
}

.logout-btn {
    position: fixed;
    top: 20px;
    right: 20px;
}

.logout-btn button {
    background-color: #ff4444 !important;
    width: auto !important;
    padding: 8px 20px !important;
}

</style>
""", unsafe_allow_html=True)

USER_CREDENTIALS = {
    "junior@company.com": {
        "password": "junior123",
        "role": "junior",
        "name": "Alex Johnson"
    },
    "senior@company.com": {
        "password": "senior123",
        "role": "senior",
        "name": "Sarah Williams"
    },
    "head@company.com": {
        "password": "head123",
        "role": "head",
        "name": "Michael Brown"
    }
}

def logout():
    st.session_state.authenticated = False
    st.session_state.user_role = None
    st.session_state.user_email = None
    st.session_state.forgot = False
    st.rerun()

def junior_dashboard():
    st.markdown('<div class="logout-btn">', unsafe_allow_html=True)
    if st.button("Logout", key="logout_junior"):
        logout()
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown(f'<div class="dashboard-title">🌟 Welcome, {st.session_state.user_name}!</div>', unsafe_allow_html=True)
    st.markdown('<div class="welcome-message">Junior Developer Dashboard</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📊 My Tasks")
        tasks = ["Complete training module", "Submit weekly report", "Attend team meeting", "Fix bug #1234", "Update documentation"]
        for i, task in enumerate(tasks[:3]):
            st.checkbox(task, key=f"task_{i}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📅 Upcoming Deadlines")
        st.info("📝 Project proposal - Due in 3 days")
        st.info("💻 Code review - Due in 5 days")
        st.info("📊 Sprint planning - Tomorrow")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📈 My Progress")
        st.progress(0.6)
        st.write("60% complete - On track")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("🏆 Recent Achievements")
        st.write("✅ Completed Python course")
        st.write("✅ First successful PR")
        st.write("⏳ Working on: React module")
        st.markdown('</div>', unsafe_allow_html=True)

def senior_dashboard():
    st.markdown('<div class="logout-btn">', unsafe_allow_html=True)
    if st.button("Logout", key="logout_senior"):
        logout()
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown(f'<div class="dashboard-title">⭐ Welcome, {st.session_state.user_name}!</div>', unsafe_allow_html=True)
    st.markdown('<div class="welcome-message">Senior Developer Dashboard</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="dashboard-stats">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="stat-box"><div class="stat-number">12</div><div class="stat-label">Team Members</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stat-box"><div class="stat-number">5</div><div class="stat-label">Active Projects</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="stat-box"><div class="stat-number">87%</div><div class="stat-label">Team Performance</div></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("👥 Team Management")
        team = ["Alex (Junior)", "Emma (Junior)", "James (Junior)", "Lisa (Junior)"]
        for member in team:
            st.write(f"• {member}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📊 Code Review Queue")
        st.write("• feature/login-page - 2 pending")
        st.write("• bugfix/api-error - 1 pending")
        st.write("• database-optimization - 3 pending")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📋 Project Overview")
        st.write("**Project Alpha**: On track - 75%")
        st.progress(0.75)
        st.write("**Project Beta**: Needs attention - 40%")
        st.progress(0.40)
        st.write("**Project Gamma**: Completed - 100%")
        st.progress(1.0)
        st.markdown('</div>', unsafe_allow_html=True)

def head_dashboard():
    st.markdown('<div class="logout-btn">', unsafe_allow_html=True)
    if st.button("Logout", key="logout_head"):
        logout()
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown(f'<div class="dashboard-title">👑 Welcome, {st.session_state.user_name}!</div>', unsafe_allow_html=True)
    st.markdown('<div class="welcome-message">Department Head Dashboard</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="dashboard-stats">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="stat-box"><div class="stat-number">45</div><div class="stat-label">Total Employees</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stat-box"><div class="stat-number">12</div><div class="stat-label">Departments</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="stat-box"><div class="stat-number">$2.5M</div><div class="stat-label">Revenue</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="stat-box"><div class="stat-number">94%</div><div class="stat-label">Growth</div></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("🏢 Organization Overview")
        st.write("**Departments**: Engineering, Sales, Marketing, HR, Finance")
        st.write("**Active Projects**: 23")
        st.write("**Hiring Status**: 5 positions open")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📈 Key Metrics")
        metrics = {
            "Employee Satisfaction": 88,
            "Customer Satisfaction": 92,
            "Project Success Rate": 85
        }
        for key, value in metrics.items():
            st.write(f"**{key}**: {value}%")
            st.progress(value/100)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📊 Department Performance")
        depts = {
            "Engineering": "95%",
            "Sales": "88%", 
            "Marketing": "92%"
        }
        for dept, perf in depts.items():
            st.write(f"**{dept}**: {perf}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("⚠️ Important Alerts")
        st.warning("Q4 budget review pending")
        st.info("Board meeting on Friday")
        st.error("Security audit scheduled")
        st.markdown('</div>', unsafe_allow_html=True)

def authenticate_user(email, password):
    if email in USER_CREDENTIALS:
        if USER_CREDENTIALS[email]["password"] == password:
            return {
                "success": True,
                "role": USER_CREDENTIALS[email]["role"],
                "name": USER_CREDENTIALS[email]["name"]
            }
    return {"success": False, "role": None, "name": None}

if st.session_state.authenticated:
    if st.session_state.user_email in USER_CREDENTIALS:
        st.session_state.user_name = USER_CREDENTIALS[st.session_state.user_email]["name"]
    
    if st.session_state.user_role == "junior":
        junior_dashboard()
    elif st.session_state.user_role == "senior":
        senior_dashboard()
    elif st.session_state.user_role == "head":
        head_dashboard()
else:
    
    col1, col2, col3 = st.columns([1,1,1])

    with col2:

        if not st.session_state.forgot:

            st.markdown('<div class="login-title">Sign In</div>', unsafe_allow_html=True)

            email = st.text_input("Email")
            password = st.text_input("Password", type="password")

            col_left, col_right = st.columns([1, 1])
            
            with col_left:
                st.markdown('<div class="forgot-link">', unsafe_allow_html=True)
                if st.button("Forgot Password?", key="forgot_btn"):
                    st.session_state.forgot = True
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col_right:
                st.markdown('<div class="signin-container">', unsafe_allow_html=True)
                login = st.button("Sign In", key="signin_btn")
                st.markdown('</div>', unsafe_allow_html=True)

            st.markdown('<div class="divider">Or sign in with</div>', unsafe_allow_html=True)

            st.markdown('<div class="social-btn">🔴 Google</div>', unsafe_allow_html=True)
            st.markdown('<div class="social-btn">🟦 Microsoft</div>', unsafe_allow_html=True)

            if login:
                if email and password:
                    auth_result = authenticate_user(email, password)
                    
                    if auth_result["success"]:
                        st.session_state.authenticated = True
                        st.session_state.user_role = auth_result["role"]
                        st.session_state.user_email = email
                        st.session_state.user_name = auth_result["name"]
                        st.rerun()  
                    else:
                        st.error("❌ Invalid email or password")
                        
                        if email or password:
                            st.info("💡 Demo credentials: Use junior@company.com / junior123, senior@company.com / senior123, or head@company.com / head123")
                else:
                    st.warning("⚠️ Please enter both email and password")

        else:
            st.markdown('<div class="login-title">Reset Password</div>', unsafe_allow_html=True)

            reset_email = st.text_input("Enter your registered email")

            if st.button("Send Reset Link", use_container_width=True):
                if reset_email in USER_CREDENTIALS:
                    st.success(f"✅ Reset link sent to {reset_email}! 📩")
                else:
                    st.error("❌ Email not found in our system")

            st.markdown('<div style="text-align: center; margin-top: 15px;">', unsafe_allow_html=True)
            if st.button("← Back to Login", key="back_btn"):
                st.session_state.forgot = False
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)