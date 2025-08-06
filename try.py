from fastapi import FastAPI,Path
from typing import Optional
from pydantic import BaseModel


app = FastAPI()

students = {
    1:{
        "name":"cr7",
        "age":40,
    },
    2:{
        "name":"messi",
        "age":30
    }
}

class NewStudent(BaseModel):
    name:str
    age:int

class UpdateStudent(BaseModel):
    name:Optional[str]=""
    age:Optional[int]=0


@app.get("/")
def index():
    return {"message":"bich "}

@app.get("/about/{id}")
def getName(id:int=Path(...,description= "specify the id",gt=0)):
    if id in students:
        return{id:students[id]}
    return{"Error":"Student does not exisit"}

@app.get("/service")
def getId(id:Optional[int]=1):
    return {id:students[id]}

@app.post("/new/{id}")
def putNew(id:int, obj : NewStudent):
    if id in students:
        return {"Error":"already exist"}
    
    students[id]=obj
    return{id:students[id]}

@app.put("/update/{id}")
def updateStudent(id:int, obj:UpdateStudent):
    if id not in students:
        return{"error":"id not found"}
    if(obj.name):
        students[id]["name"]=obj.name
    if(obj.age):
        students[id]["age"]=obj.age
    return {id:students[id]}

@app.delete("/delete/{id}")
def deleteStudent(id:int):
    if id not in students:
        return {"error":"not found"}
    del students[id]
    return {"message":"deleted"}