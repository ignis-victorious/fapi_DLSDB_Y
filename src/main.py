#
#  Import LIBRARIES
from fastapi import APIRouter, FastAPI

#  Import FILES
from .routes.task import task_router

#  ______________________


app = FastAPI()
router = APIRouter()


@router.get(path="/hello")
def main() -> dict[str, str]:
    return {"message": "Hello World"}


app.include_router(router=router)
app.include_router(router=task_router, prefix="/tasks")


#
#  Import LIBRARIES
#  Import FILES
#
#  ______________________
