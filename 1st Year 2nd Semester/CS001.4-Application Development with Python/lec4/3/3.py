name=input("enter student name:")
subject=input("Enter your Subject:")
marks=input("Enter marks:")




with open("student.txt","w") as file:
    file.write("student name:"+name+"\n")
    file.write("student name:"+ subject+"\n")
    file.write("student name:"+marks+"\n")
print("file saved successfully.")