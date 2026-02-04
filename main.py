from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel

from agents.planner import plan_task
from agents.executor import execute_plan
from agents.verifier import verify

app = FastAPI(title="AI Operations Assistant")


class TaskRequest(BaseModel):
    task: str


@app.get("/")
def health():
    return {"status": "alive"}


@app.post("/execute")
def execute(request: TaskRequest):
    try:
        # 1. Plan
        plan = plan_task(request.task)

        # 2. Execute
        execution_result = execute_plan(plan)

        # 3. Verify
        final_result = verify(request.task, execution_result)

        return final_result

    except Exception as e:
        # 🚑 Absolute last-resort safety net
        return {
            "error": "Unhandled execution error",
            "details": str(e),
            "verified": False
        }
