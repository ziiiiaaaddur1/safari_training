#EXERCICE1:
first_list=["python","java","python","C","python"]
print(first_list.count("python"))
print(first_list.index("python"))

#EXERCICE2:
list=[12.99,24.50, 5.75,9.99,14.50]
z=0
for i in list:
  z=z+i
print(z)

#EXERCICE3:
list1=[1,2,3,4,5]
liste2=[1]
for i in list1 :
  exist=False
  for j in liste2:
    if i==j :
      print(True)
      exit=True
      break
    else:
      print(False)
  if exit:
     break
  
  #PROJECT3_QUIZ

import streamlit as st 
st.title("SIMPLE QUIZ APP")
 

question=["what is the capital of Morocco?","what the capital of France?","what is the capital of Italy"]
choices=[ ["Tinduf","Casablanca","Rabat"] , ["paris","tokyo","Rio" ],["roma","berlin","helsenky"]]
answers=["Rabat" , "paris","roma"]
user=[]

for i in range(len(question)):
  st.header(question[i])
  p=st.radio( "shoose your answer:",choices[i] , key=str(i)+ question[i], index=None)
  user.insert(i,p)

if st.button("see the results"):
  if user == answers :
    st.write("your aswer is correct")
  else:
    st.write("your answer is false")   
   

  
  


 

