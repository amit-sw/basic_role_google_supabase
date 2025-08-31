import streamlit as st
from verified_ui import show_ui_role_based
from supabase_integration import get_supabase_client, get_user_from_db

def show_ui(user):
    if user and user.get("email_verified", False):
        supabase = get_supabase_client()
        if supabase:
            user_record = get_user_from_db(supabase, user['email'])
            role= user_record.get("role", "guest") if user_record else "guest"
            show_ui_role_based(user,role)
        else:
            st.error("Could not connect to Supabase.")
    else:
        st.warning("Please log in with a verified email to access the app.")    

def login_screen():
    st.button("🔑 Log in with Google", type="secondary", on_click=st.login)

if not st.user.is_logged_in:
    login_screen()
else:
    show_ui(st.user)