from fastapi import FastAPI , Path
#fast api is a package from where we import the class FASTAPI.the we create an object of it and use it
from typing import Optional
#It helps developers specify the types of variables, function arguments, return values, and more 
from pydantic import BaseModel
#When someone sends data to your FastAPI backend (like a form or JSON from the frontend), FastAPI uses Pydantic to do the following . it checks if the format passed to backend is same as expected.


#RUNNING : uvicorn filename:app --reload


app = FastAPI() #object of FastAPI


'''
  get - used to get information from a db/server
  post - used to put information to db/server
  put - used to update a data in db/server
  delete - used to delete information in db/server

'''
#consider this as the database in backend
students = {
    1:{
        "name":"saurav",
        "age" : 21,
        "year":"year-22"
    },
     2:{
        "name":"john",
        "age" : 31,
        "year":"year-11"
    },
     3:{
        "name":"tom",
        "age" : 12,
        "year":"year-32"
    }
}

#this is the pydantic model which the backend expect to recieve when post method is called.
#for update i cannot use this class since for creating a new value i need all these values and for updating i need only 1 or 2 values . I need to make all of it as optional but it should not be optional when it comes to create.

class New_Student_For_Post(BaseModel):
    name:str
    age:int
    year:str


class Update_Student(BaseModel):
    name:Optional[str] = None
    age:Optional[int] = None
    year:Optional[str] = None


@app.get("/") #home page . the index method will be called whenever someone visit the home page
def index():
    return {"students":students} #return should be a json

#Path Parameter (Part of the URL path) - will be marked as required in url/docs
@app.get("/get-student/{student_id}") #dynamic url, whenever i go to this url(http://127.0.0.1:8000/get-student/1) I run this function where student_id is the parameter and return the value   
def get_student(student_id:int = Path(...,description="Id of the student you wish to retireve",gt=0)): # Path() is used for deeclaring metadata about a path parameter.  Path(None) is like setting a default value ,instead here we can use Path(...) to make it required, Description refers to the description in url/docs and gt is the conditon for student_id
    return students[student_id]

# Query Parameter (After the ? in the URL) URL = http://127.0.0.1:8000/getstudent-by-name?name=saurav
#they are not required
@app.get("/getstudent-by-name")
def get_student(name:Optional[str]=None):  #"name" is an optional **query parameter** of type string. If the user doesn’t provide a value, name will default to None.
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
        return {"Data" : "Not Found"}
    
@app.get("/testing")
def testing(*, name:Optional[str]=None , test:int): #here name is an optional parameter and test is a requried parameter. But python does not allow this order (required after optional parameter). So to solve this we put * in beginning or just change the order of parameter.All parameters after * must be passed as keyword arguments, not as positional arguments.
#URL = http://127.0.0.1:8000/testing?test=1
    return {"Data":"Tessting"}

#Combining a path parameter and query parameter
#URL = http://127.0.0.1:8000/getname/1?name="saurav"
@app.get("/getname/{student_id}")
def getname(*,student_id:int ,name:Optional[str]=None):
    if(name):
        return {student_id : students[student_id]["class"]}
    return {student_id : students[student_id]}

@app.post("/create-student/{student_id}")
def create_student(student_id:int , student:New_Student_For_Post): #student is like an object of class specified.whenevr we call the post method we have to pass them as the response body (check url/docs)
    if(student_id in students):
        return {"Error":"ID already exist"}
    students[student_id]=student #create a key value pair in dictionary and specify the body in url/docs(response body)
    
    
    #or you can specify here as this and you have to give body in response body in url/docs
    # students[student_id] = {
    #     "name": student.name,
    #     "age": student.age,
    #     "year": student.year
    # }
    
    return {student_id:students[student_id]}


@app.put("/update-student/{student_id}")
def update(student_id:int , student:Update_Student):
    if student_id not in students:
        return {"Error":"ID does not exist"}
    
    #for the statement below it causes an issue.That is whenever we click on update we have to update all the values like name,age ,and year.But actually  we might need to update only one thing .So we have to use conditions.
    # students[student_id]=student

    if student.name is not None: #when we are updating name if the value given to name is notnull then only we need to update name
        students[student_id]["name"]=student.name
    if student.age is not None:
        students[student_id]["age"]=student.age
    if student.year is not None:
        students[student_id]["year"]=student.year

    return {
            "message":"Updated Successfully",
            "student":students[student_id]
            }

@app.delete("/delete-student/{student_id}")
def delete(student_id:int ):
    if student_id not in students:
        return{"Error":"ID does not exist"}
    
    del students[student_id]
    return {"message":"Student deleted"}