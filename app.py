import streamlit as st



# Page config
st.set_page_config(page_title="Mediverse", layout="wide")

# Header / Navigation
st.markdown("""
    <style>
        .nav-buttons {
            display: flex;
            gap: 20px;
            justify-content: flex-end;
            padding: 10px 0;
        }
        .footer {
            text-align: center;
            font-size: 14px;
            color: #aaa;
            margin-top: 50px;
            padding: 20px;
            border-top: 1px solid #eee;
        }
        .content {
            display: flex;
            gap: 40px;
            align-items: center;
            margin-top: 40px;
        }
        .description {
            max-width: 600px;
            font-size: 18px;
            line-height: 1.6;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("Mediverse")

# Navigation buttons (simulate nav)
st.markdown('<div class="nav-buttons">', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)

if st.button("Home"):
    st.switch_page("app")
         

if st.button("Prescription"):
    st.switch_page("page1.py")

if st.button("Menu of Tablet"):
    st.switch_page("page2.py")

st.button("Contact")
st.markdown('</div>', unsafe_allow_html=True)
 
    



# Main content area
st.markdown('<div class="content">', unsafe_allow_html=True)

# Left side - Image
col_img, col_text = st.columns([1, 2])
with col_img:
    st.image("https://t4.ftcdn.net/jpg/02/65/95/81/360_F_265958166_YTEL6wHpfxnPlN9nNYxL7UKHiOWCln59.jpg", caption="pescriptionist", use_container_width=True)

# Right side - Description
with col_text:
     # Example in main_app.py  
     st.markdown("""
        <div class="description">
            <h3>Prescription Verification Details</h3>
                At Mediverse, we provide the details and the best way to utilise the medicens.</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
    <div class="footer">
        &copy; 2025 Mediverse Health Inc. | All rights reserved | Contact: support@mediverse.com
    </div>
""", unsafe_allow_html=True)
