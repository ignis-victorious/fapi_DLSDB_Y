#
#  Import LIBRARIES

from fastapi import APIRouter, Body

#  Import FILES
from ..data.task_db import task_list
from ..models.models import StatusType

#
#  ______________________


task_router = APIRouter(tags=["elle"])


@task_router.get(path="/")
def get() -> dict[str, list[dict[str, str]]]:
    return {"task": task_list}


# @task_router.get(path="/")
# def get() -> dict[str, list[dict[str, str]]]:
#     return {"task": task_list}


# "Nueva Tarea"
@task_router.post(path="/")
def add(task: str = Body()) -> dict[str, list[dict[str, str]]]:
    task_list.append({"task": task, "status": StatusType.PENDING})
    return {"task": task_list}


# @task_router.post(path="/{task}")
# def add(task: str) -> dict[str, list[dict[str, str]]]:
#     task_list.append({"task": task, "status": StatusType.PENDING})
#     return {"task": task_list}


@task_router.put(path="/")
def update(index: int, status: StatusType, task: str = Body()) -> dict[str, list[dict[str, str]]]:
    task_list[index]["task"] = task
    task_list[index]["status"] = status
    return {"task": task_list}


# @task_router.put(path="/")
# def update(index: int, task: str, status: StatusType) -> dict[str, list[dict[str, str]]]:
#     task_list[index]["task"] = task
#     task_list[index]["status"] = status
#     return {"task": task_list}


@task_router.delete(path="/")
def delete(index: int) -> dict[str, list[dict[str, str]]]:
    del task_list[index]
    return {"task": task_list}
