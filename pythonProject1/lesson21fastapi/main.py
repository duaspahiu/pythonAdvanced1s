from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def roobt():
    return{"message":"hello world"}

@app.get("/items/")

def read_items():
    return{"items":["items1","items2","items3"]}

@app.put("/items/{item_id}")
def upadte_item(item_id:int,name:str,price:float):
    return {"item_id":item_id,"item_name":name,"item_price":price}

@app.post("/items/create")
def create_item(name:str,price:float):
    return {"titem_name":name,"item_price":price}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"message": f"Item {item_id} deleted"}