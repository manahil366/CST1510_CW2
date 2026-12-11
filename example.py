import streamlit as st

st.title("Hello !!!")
st.markdown(
    """ 
    This is GUI for your second coursework in CST1510. 

    **[There's :rainbow[so much] you can build!]**
    
    We prepared a few examples for you to get started. Just 
    click on the buttons above and discover what you can do 
    with Streamlit. 
    """
)

if st.button("Send balloons!"):
    st.balloons()
