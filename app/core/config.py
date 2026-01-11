from pydantic_settings import BaseSettings

class Setting(BaseSettings):
    PROJECT_NAME:str = "FastAPI Social media"
    API_V1_STR:str = "/api/vi"
    
    
    #DB
    DATABASE_URL:str 
    
    #SECURITY
    ACCESS_TOKEN_EXPIRE_MINUTE:int = 15
    ALGORITHM:str = ""
    SECRET_KEY:str = ""
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        

settings = Setting()
    