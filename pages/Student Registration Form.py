
#PROJECT 4:
import streamlit as st
import string 
import random

if 'student' not in st.session_state:
       st.session_state.student=[]

st.title("Student Registration Form")
name = st.text_input("Full Name")
age=st.number_input(" Enter Your Age" , max_value=60 , min_value=0)
choices=["FEMALE","MALE"]
select=["ENGLISH","FRENCH","MATH","PHYSICS"]

gender=st.radio("Type OF Gender", choices ,index=None)


p=st.multiselect("Select Courses",options=select)


if st.button("Registration"): 
  st.write('clicked')
  if name and age and gender and p:
     st.success("✅Registred Succesfully")
     st.header("Regestred Students")
     st.session_state.student.append((name,age,gender,p))
     for i in st.session_state.student:
        x = ",".join(i[3])
        st.write(i[0],i[1],i[2],x)




  if not name:
     st.warning("❌Enter Your NAME!")
  if not age:
     st.warning("❌Enter Your Age!")
  if not gender:
     st.warning("❌Enter Your GENDER!")
  if not  p :
     st.warning("❌Select a COURSE!")




  

