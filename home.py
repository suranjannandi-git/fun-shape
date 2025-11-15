# app.py
import streamlit as st
import datetime as dt
import random

# Initialize session state
if 'shape' not in st.session_state:
    st.session_state.shape = 'Circle'
    st.session_state.size = 50
    st.session_state.top = random.randint(10, 70)
    st.session_state.left = random.randint(10, 70)

# List of shapes
shapes = ['Circle', 'Square', 'Triangle', 'Rectangle', 'Pentagon']

# Generate random size
def random_size():
    return random.randint(30, 150)

# Generate random position
def random_position():
    return random.randint(10, 70), random.randint(10, 70)

# Change shape, size, and position
def change_shape():
    st.session_state.shape = random.choice(shapes)
    st.session_state.size = random_size()
    st.session_state.top, st.session_state.left = random_position()

# Title
st.title("🎨 Random Shape Generator")

if st.button("Change Shape"):
    print("Displayed shape", dt.datetime.now(), flush=True)
    change_shape()

# Shape properties
shape = st.session_state.shape
size = st.session_state.size
top = st.session_state.top
left = st.session_state.left
color = f"#{random.randint(0, 0xFFFFFF):06x}"  # random color

# Generate shape HTML with random position
shape_html = ""
position_style = f"position:absolute; top:{top}vh; left:{left}vw;"

if shape == 'Circle':
    shape_html = f"<div style='width:{size}px; height:{size}px; background-color:{color}; border-radius:50%; {position_style}'></div>"
elif shape == 'Square':
    shape_html = f"<div style='width:{size}px; height:{size}px; background-color:{color}; {position_style}'></div>"
elif shape == 'Rectangle':
    width = size
    height = random_size()
    shape_html = f"<div style='width:{width}px; height:{height}px; background-color:{color}; {position_style}'></div>"
elif shape == 'Triangle':
    shape_html = f"""
    <div style='width: 0; height: 0; border-left:{size//2}px solid transparent;
                border-right:{size//2}px solid transparent;
                border-bottom:{size}px solid {color};
                {position_style}'></div>
    """
elif shape == 'Pentagon':
    shape_html = f"""
    <div style='width:0; border-style:solid; border-width:0 {size//2}px {size}px {size//2}px;
                border-color:transparent transparent {color} transparent;
                {position_style}'></div>
    """

# Add container to allow absolute positioning
st.markdown(f"<div style='position:relative; height:80vh;'>{shape_html}</div>", unsafe_allow_html=True)
