
<<<<<<< Updated upstream
from fastapi import FastAPI


app = FastAPI()

@app.get("/")

def root():
    return \
        {"message":"hello from to blinkpinkja"}
=======
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import read_robots, save_robots

app = FastAPI(
    title="BLINKPINKJA API Dashboard",
    description="Technology and Data Management System",
    version="2.0.0"
)


# ROBOT MODEL
class Robot(BaseModel):
    name: str
    type: str
    status: str


# HOME
@app.get("/")
def home():
    return {
        "company": "BLINKPINKJA",
        "message": "Welcome to BLINKPINKJA API",
        "status": "Online"
    }


# STATISTICS
@app.get("/statistics")
def statistics():
    data = read_robots()
    robots = data["robots"]

    return {
        "total_robots": len(robots),
        "active_robots": sum(
            1 for r in robots if r["status"] == "Active"
        ),
        "online_robots": sum(
            1 for r in robots if r["status"] == "Online"
        )
    }


# API STATUS
@app.get("/status")
def api_status():
    return {
        "api": "Online",
        "database": "Connected",
        "system": "Operational"
    }


# CYBERSECURITY
@app.get("/cybersecurity")
def cybersecurity():
    return {
        "firewall": "Active",
        "protection": "Enabled",
        "security_system": "Running"
    }


# GET ALL ROBOTS
@app.get("/robots")
def get_robots():
    return read_robots()


# GET ONE ROBOT
@app.get("/robots/{robot_id}")
def get_robot(robot_id: int):
    data = read_robots()

    for robot in data["robots"]:
        if robot["id"] == robot_id:
            return robot

    raise HTTPException(404, "Robot not found")


# POST - ADD ROBOT
@app.post("/robots")
def add_robot(robot: Robot):
    data = read_robots()

    new_id = max(
        [r["id"] for r in data["robots"]],
        default=0
    ) + 1

    new_robot = {
        "id": new_id,
        **robot.model_dump()
    }

    data["robots"].append(new_robot)
    save_robots(data)

    return {
        "message": "Robot added successfully",
        "robot": new_robot
    }


# PUT - UPDATE ROBOT
@app.put("/robots/{robot_id}")
def update_robot(robot_id: int, updated_robot: Robot):
    data = read_robots()

    for index, robot in enumerate(data["robots"]):
        if robot["id"] == robot_id:

            data["robots"][index] = {
                "id": robot_id,
                **updated_robot.model_dump()
            }

            save_robots(data)

            return {
                "message": "Robot updated successfully",
                "robot": data["robots"][index]
            }

    raise HTTPException(404, "Robot not found")


# DELETE - REMOVE ROBOT
@app.delete("/robots/{robot_id}")
def delete_robot(robot_id: int):
    data = read_robots()

    for robot in data["robots"]:
        if robot["id"] == robot_id:

            data["robots"].remove(robot)
            save_robots(data)

            return {
                "message": "Robot deleted successfully",
                "id": robot_id
            }

    raise HTTPException(404, "Robot not found")
>>>>>>> Stashed changes
