from pydantic import BaseModel  
from typing import Literal

class TicketBase(BaseModel):  
    description:str  
    status:Literal["Open","Resolved","Close","Canceled"]="open"
    priority:Literal["High","Low","Medium"]  


class TicketCreate(TicketBase):  
    id:int | None=None  
