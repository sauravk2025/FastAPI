from fastapi import FastAPI,Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

cars = {

    1:{
        "name":"xcent",
        "model":2020,
    },
    2:{
        "name":"amaze",
        "model":2023,
    }
    ,
    3:{
        "name":"matiz",
        "model":2000,
    }}


class NewCar(BaseModel):
    name:str
    model:int

class UpdateCar(BaseModel):
    name:Optional[str]=None
    model:Optional[int]=None

@app.get("/")
def index():
    return {"message":"hello"} 

@app.get("/get-cars/{car_id}")
def getcar(car_id:int = Path(...,description="Enter the car number",gt=0)):
    for id in cars:
        if id == car_id:
            return {"car found":cars[car_id]}
    return {"error":"Car not found"}

@app.get("/get-by-name")
def getcar(name:Optional[str]=None):
    if(name):
        for id in cars:
            if cars[id]["name"]==name:
                return{name:cars[id]}
    return {"error":"Car does not exist"}

@app.post("/buy-a-car/{car_id}")
def buy(car_id:int, carobj : NewCar):
    if car_id in cars:
        return {"Car already exist":cars[car_id]}
    cars[car_id]=carobj
    return {car_id:cars[car_id]}

@app.post("/buy-by-name/")
def buyacar(*,yr:Optional[str]=None,id:int,carobj:NewCar):
    if id in cars:
        return {"Car already exist":cars[id]}
    cars[id] = carobj
    return {cars[id]:cars[id][yr]}


@app.put("/test-car/{id}")
def test(id:int,updateobj:UpdateCar):
    if id not in cars:
        return {"message":"car does not exist here"}
    
    if updateobj.name is not None:
        cars[id]["name"] = updateobj.name

    if updateobj.model is not None:
        cars[id]["model"] = updateobj.model
    

    return {id:cars[id]}
    
@app.delete("/delete-car/{id}")
def delete(id:int):
    if id not in cars:
        return {"message":"car does not exist"}
    del cars[id]