#  
#  Import LIBRARIES
from fastapi import FastAPI, APIRouter
#  Import FILES
# 
#  ______________________


app = FastAPI()
router2=APIRouter()



@router2.get("/")
def main():
    return {"message": "Hello World"}

app.include_router(router=router2)


#  
#  Import LIBRARIES
#  Import FILES
# 
#  ______________________
