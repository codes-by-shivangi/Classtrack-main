import streamlit as st

def header_home():
     logo_url = "https://i.ibb.co/TMsWTmz0/Classtrack-Education-Badge-Logo.png" 

     st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-top:0px; margin-bottom:35px">
            <img src="{logo_url}" style="width:400px;max-width: 90%;height:auto;object-fit:contain;background: transparent;"/>            
        </div>
    """, unsafe_allow_html=True)

def header_dashboard():
     logo_url = "https://i.ibb.co/N2VFjCSc/Classtrack-Education-Logo-1.png"
     st.markdown(f"""
        <div style="display:flex;flex-direction:row; align-items:center; justify-content:flex-start;width:100%; gap:10px;flex-wrap:nowrap;margin-top:-80px;">
            <img src="{logo_url}" style="height:300px; flex-shrink:0;"/>
        </div>

        """,unsafe_allow_html=True)