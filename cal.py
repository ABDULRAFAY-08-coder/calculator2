import streamlit as st
st.title("calculator")

num1=st.number_input("enter first number:")
num2=st.number_input("enter second number:")


op=st.selectbox("choose opeartor",["+","-","*","/"])

if op == "+":
    st.success(num1+num2)

elif op =="-":
    st.success(num1-num2)

elif op=="*": 
    st.success(num1*num2)

elif op=="/":
    st.success(num1/num2)

else:
    st.error("syntax error")