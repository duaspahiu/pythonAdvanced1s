
from fastapi import FastAPI
from models import Developer,Project
app = FastAPI()

@app.postt("/developers")
def developer(develeoper: Developer):
    return {"message":"developer created successfully","developer":develeoper}

@app.get("/project")
def create_project(project: Project):
    return {"message":"project created successfully",
            "project": project}

@app.get("/projects")
def get_projects():
    # this is a sample project, in a real
    # application you 'd fetch this from database
    sample_projects = Project(
        title="Sample Project",
        description="this is a sample project",
        language=["python","JavaScript"],
        lead_Developer=Developer(name="Donjeta",experience=10)

    )
    return sample_projects:[sample_project]}