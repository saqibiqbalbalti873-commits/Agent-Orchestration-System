
from fastapi import APIRouter, HTTPException

from app.models.task import TaskRequest, TaskResponse
from app.agents.ai_agent import run_agent

router = APIRouter(
    prefix="/api/v1/agents",
    tags=["AI Agents"]
)


@router.post("/run", response_model=TaskResponse)
def execute_agent(request: TaskRequest):
    try:
        answer = run_agent(request.task)

        return TaskResponse(
            status="completed",
            provider="ollama",
            answer=answer
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error))

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI provider request failed: {str(error)}"
        )
