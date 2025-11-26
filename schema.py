from pydantic import BaseModel,EmailStr,Field

class UserSchema(BaseModel):
    userName: str = Field(...)
    password: str = Field(...)

class translationRequest(BaseModel):
    text: str
    language:str

class translationResponse(BaseModel):
    text: str
    sentiment: str
    score: int
    confidence: float

class TokenData(BaseModel):
    user_id: int
