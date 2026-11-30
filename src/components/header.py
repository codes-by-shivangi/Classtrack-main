import streamlit as st

def header_home():
     logo_url = "https://i.ibb.co/TMsWTmz0/Classtrack-Education-Badge-Logo.png" 

     st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-top:20px; margin-bottom:35px">
            <img src="{logo_url}" style="width:150px;height:150px;object-fit:contain;border-radius:25px;"/>            
        </div>
    """, unsafe_allow_html=True)

def header_dashboard():
     logo_url = "https://i.ibb.co/vxW33Prs/classtrack-logo.png"

     st.markdown(f"""
        <div style="display:flex;flex-direction:row; align-items:center; justify-content:flex-start;width:100%; gap:10px;flex-wrap:nowrap;">
            <img src="{logo_url}" style="height:100px; flex-shrink:0;"/>
            <h2 style="text-align:left; color:#5865F2;margin:0;line-height:1.1;">CLASS<br/> TRACK</h2>
        </div>

        """,unsafe_allow_html=True)