import streamlit as st
import string 
import random

has_lower=False
has_upper=False
has_digit=False
has_string=False
has_punctuation=False


st.title("password strenght checker")
text = st.text_input("Enter the password",type="password")

if text:
    st.header("condition text")
    if len(text)>=8:
        st.write("✅ lenght>=8")
        has_string = True
    if len (text)<=8:   
        st.write("❌  lenght<=8")
    
    for letter in  text:
        if letter.islower():
            has_lower =True
        
        if letter.isupper():
            has_upper=True

        if letter.isdigit():
            has_digit=True
            

        if letter in  string.punctuation:
            has_punctuation=True

    
    
    if has_lower : 
        st.write("✅ has lowers")
    else: 
        st.write("❌ has lowers")

    if has_upper:
        st.write("✅ has uppers")
    else:
        st.write("❌ has uppers")  

    if has_digit:
        st.write("✅ has a digit")
    else:
        st.write("❌ has not any digits")    

    if has_punctuation :
        st.write("✅ has a punctuation")
    else:
        st.write("❌ has not punctuation")

    if has_lower and has_upper and has_digit and has_string and has_punctuation :
        st.write("✅ GOOD PASSWORD")
    else:
        st.write("❌ WEAK PASSWORD")

        st.title("Generate a strong Password ")
        
        st.number_input("Number of letters (upper/lozer)")

        st.number_input("Number of digits")

        st.number_input("Number of special characters")


   








    


    




