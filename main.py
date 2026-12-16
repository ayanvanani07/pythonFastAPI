from fastapi import FastAPI
from typing import Optional
from src.routes.user_auth import user_router, product_router
app = FastAPI()

app.include_router(user_router)
app.include_router(product_router)

@app.get('/')
def hello():
    return 'hello'

# @app.get('/numbers/{number1}')
# def read_item(number1 : int):
#     return {'numbers1': number1}

# @app.get('/user-details/')
# def read_items(numbers1 : Optional[int] = 0, numbers2 : int = 10):
#     return {'numbers 1' : numbers1, 'numbers 2': numbers2}

# @app.get('/info')
# def read_items(name : str, age: Optional[int], mobNo: int):
#     return {'your name : ', name, 'age is :', age, 'mobile NO :', mobNo}