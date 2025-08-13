import streamlit as st 

st.title("WELCOME INTO TEXT ANALYSER WEB APP")
text = st.text_area("Enter the text to analyse")

uppercase = st.checkbox("Do you want to convert string to uppercase")
lowercase= st.checkbox("Do you want to convert sting to lowercase")
index=st.checkbox("Do you want to search for index")
string=st.checkbox("Do you want to slice the string")
string_len=st.checkbox("Do you wantto calculate the len")
characters=st.checkbox("Do you want to replace a characters")



if text : 
    if uppercase : 
     st.header("string to uppercase converter")
     st.write("converting the string to uppercase" , text.upper())
     st.divider()

    if lowercase:
     st.header("string to lowercase converter")
     st.write("converting the string to lowercase" ,text.upper())
     st.divider()


    if index:
        st.header("string the search") 
        text1 = st.text_input("enter the key do you want to find")
        if text1:
            st.write("the index of ",text,"is",text.find(text1))
            st.divider()

    if slice:
        st.header("string the slicer")
        z=st.slider("z",0, len(text) , (0,len(text)))
        st.write(z[0] , z[1])
        st.write(text[z[0]:z[1]])

       


       


    