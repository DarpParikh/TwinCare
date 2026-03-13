from pydantic import BaseModel

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict

class LoginResponse(BaseModel):
    message: str
    access_token: str
    token_type: str
    user: dict
