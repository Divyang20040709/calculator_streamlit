# Calculator usint streamlit 

import streamlit as st

st.text("Welcome to my Mini Calculator")

n1 = st.number_input("Enter first number")
n2 = st.number_input("Enter second number")

col1, col2, col3, col4 = st.columns(4)

with col1:
    Sum = st.button("Sum")
with col2:
    Sub = st.button("Sub")
with col3:
    Mul = st.button("Mul")
with col4:
    Div = st.button("Div")

if Sum:
    ans = n1 + n2 
    st.text("The sum of {} and {} is {}".format(n1, n2, ans))
if Sub:
    ans = n1 - n2
    st.text("The difference of {} and {} is {}". format(n1, n2, ans))
if Mul:
    ans = n1 * n2
    st.text("The Product of {} and {} is {}".format(n1, n2, ans))
if Div:
    ans = n1 / n2
    st.text("The division of {} and {} is {}".format(n1, n2, ans))

