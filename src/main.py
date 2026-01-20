#
#  Import LIBRARIES
from fastapi import APIRouter, FastAPI, Path, Query

#  Import FILES
from .routes.task import task_router

#  ______________________


app = FastAPI()
router = APIRouter(tags=["root"])


@router.get(path="/hello")
def main() -> dict[str, str]:
    return {"message": "Hello World"}


@app.get(path="/e_page")
def page(page: int = Query(default=10, ge=1, lt=20), size: int = Query(default=5, ge=5, lt=20)) -> dict[str, int]:
    return {"page": page, "size": size}


@app.get(path="/e_phone")  # +34 111 12-34-56
def e_phone(phone: str = Query(regex=r"^(\(?\+[\d]{1,3}\)?)?\s?([\d]{1,5})\s?([\d][\s\.-]?){6,7}$")) -> dict[str, str]:
    return {"phone": phone}


@app.get(path="/ep_phone")  # +34 111 12-34-56
def ep_phone(phone: str = Path(regex=r"^(\(?\+[\d]{1,3}\)?)?\s?([\d]{1,5})\s?([\d][\s\.-]?){6,7}$")) -> dict[str, str]:
    return {"phone": phone}


app.include_router(router=router)
app.include_router(router=task_router, prefix="/tasks")


#
#  Import LIBRARIES
#  Import FILES
#
#  ______________________
