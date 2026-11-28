from pydantic import BaseModel

class CredentialsData(BaseModel):
    username: str = ""
    password: str = ""
