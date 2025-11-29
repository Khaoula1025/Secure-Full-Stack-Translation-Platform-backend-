from jose import jwt,JWTError
import time
import os
from dotenv import load_dotenv
from fastapi import Cookie , HTTPException,Depends

load_dotenv()

jwtSecret=os.getenv('secret')

def api_key_cookie(access_token: str =Cookie(None)):
    if not access_token :
        raise HTTPException(status_code=401, detail="Not authenticated")
    return access_token
    
def signJwt(user_id:str):
    payload={
      "user_id":user_id,
      "expires": time.time() +800
    }
    token=jwt.encode(payload,jwtSecret,algorithm='HS256')
    return {
        'access_token':token,
        'token_type':'bearer'
    }

def get_current_user(token: str = Depends(api_key_cookie)):
    try:
        payload =jwt.decode(token,jwtSecret,algorithms='HS256')
        return payload
    except JWTError:
        raise HTTPException(status_code=401,detail="user not found")