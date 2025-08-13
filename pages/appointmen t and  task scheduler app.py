import streamlit as st

task=[]
try:
    file=open("file.txt", "r")
    for z in file.readlines():
         if z.strip() != '' : 
            data=z.split(",")
            dict={"title":data[0],"Date":data[1], "time":data[2],"category":data[3],"status":data[4]}
            task.append(dict)
    file.close()
except FileNotFoundError :
     print('file no founded') 

list1=["work","personal","urgent"]
list2=["pending","completed"]

st.title("appointmen t and  task scheduler app")
title=st.text_input("Task title:")
Date=st.date_input("Enter date:",value=None)
time=st.time_input("Enter time:",value=None)
category=st.selectbox("select category" , options=list1)
status=st.radio("select status", options=list2)
add=st.button("add task")

if add:
    if not title:
        st.warning("please write the task title")
    if not Date:
         st.warning("please write the DATE")
    if not time:
         st.warning("please write the TIME")
    if not category:
         st.warning("please shoose the CATEGORY")
    if not status:
         st.warning("please shoose the STATUS")
    if title and Date and time and category and status:
        st.success("YOUR TASK HAS BEEN REGISTER SUCCESSFULY")
        d={"title":title , "date":Date,"time":time ,"category":category , "status":status }
        task.append(d)
        try:
           file = open("file.txt" , 'a')
           file.write(title + "\n" + str(Date) + "\n" + str(time) + "\n" + category+ "\n" +status + '\n')
           file.close()
        except FileNotFoundError:
            print("FILE NOT FOUND")

for i in task:
    st.write("title:",i["title"],"date:",i['Date'],"time:",i["time"], "category:",i["category"],"statuts:",i["status"])
