from fastapi import FastAPI, Body,Depends,Response , HTTPException, status
from models import User
from schema import UserSchema,translationRequest
# from auth.jwt_handler import signJWT ,get_current_user
# from auth.auth_router import check_user
from auth.authHelper import signJwt,get_current_user
from sqlalchemy.orm import Session 
from database import get_db
from database import engine , Base
from helperFunctions.translate_model import translate_text

app = FastAPI(
    description="API d'analyse de sentiment avec authentification JWT"
)
Base.metadata.create_all(bind=engine)
@app.get('/')
def hello():
    return 'welcome back '

@app.post('/signUp')
async def createUser(user:UserSchema=Body(...),db:Session=Depends(get_db)):
    new_user=User(
        userName=user.userName,
        password=user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return 'sign up succesfully'

@app.post('/login')
async def login(response:Response,user:UserSchema=Body(...),db:Session = Depends(get_db)):
    find_user=db.query(User).filter(User.userName==user.userName,User.password==user.password)
    if find_user :
       token = signJwt(user.userName)
       response.set_cookie(
           key='access_token',
           value=token['access_token'],
           httponly=True,
           samesite='none',
           secure=True
       )
       return {'message':'Login succesful'}
    else:
        return ' wrong loading data'
    
@app.post('/translate')
async def translate(request:translationRequest ,dependencies=Depends(get_current_user)):
   response = await translate_text(request.text,request.language)
   return response 

