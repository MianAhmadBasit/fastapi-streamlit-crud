from fastapi import FastAPI

app = FastAPI()


work_employe = [
    {"id": 1, "name": "Ahmad", "email": "ahmad@example.com"} , 
    {"id": 2, "name": "Ali", "email": "ali@example.com"}
]


@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.get("/employe")
def get_employe():
    return work_employe


@app.get("/about")
def read_about():
    return {"ahmad": "hi ahmad"}





@app.get("/contact")
def contact():
    print("contact page")
    return {"message": "Contact page"}




# crud operations for products  
# create post
#  read get
#  update  put 
#  delete  delete



# python -m fastapi dev class1.py

