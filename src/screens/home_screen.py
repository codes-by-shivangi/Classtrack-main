import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.UI.base_layout import style_base_layout,style_background_home

def home_screen():

   
    style_base_layout()
    style_background_home()

    header_home()
    
    col1,col2 = st.columns(2,gap="large")

    with col1:
        st.header("I am Student")
        st.image("https://i.ibb.co/GfNCmY0R/Cheerful-Student-Portal-Welcome.png", width=145)
        if st.button("Student Portal",type="primary",icon=":material/arrow_outward:",icon_position="right"):
            st.session_state["login_type"] = "student"
            st.rerun()
        

    with col2:
        st.header("I am Teacher")
        st.image("https://i.ibb.co/chSFH8v1/Friendly-3-D-Teacher-Portal-Illustration.png", width=145)
        if st.button("Teacher Portal",type="primary",icon=":material/arrow_outward:",icon_position="right"):
            st.session_state["login_type"] = 'teacher'
            st.rerun()

    footer_home()