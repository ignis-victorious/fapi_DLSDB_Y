#
#  Import LIBRARIES
from fastapi import APIRouter

#  Import FILES
from ..data.task_db import task_list

#
#  ______________________


task_router = APIRouter()


@task_router.get(path="/")
def get() -> dict[str, list[str]]:
    return {"task": task_list}


@task_router.post(path="/{task}")
def add(task: str) -> dict[str, list[str]]:
    task_list.append(task)
    return {"task": task_list}


@task_router.put(path="/")
def update(index: int, task: str) -> dict[str, str]:
    task_list[index] = task
    return {"task": "task"}


@task_router.delete(path="/")
def delete(index: int) -> dict[str, list[str]]:
    del task_list[index]
    return {"task": task_list}
