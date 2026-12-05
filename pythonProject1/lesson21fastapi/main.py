from fastapi import FASTAPI

app = fastapi()


@app.get("/")
def roobt():
    return {"message":"hello world"}

app.get("/items/")

def read_items():
    return{"items":["items1","items2","items3"]}