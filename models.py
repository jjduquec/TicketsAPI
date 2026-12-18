from pydantic import BaseModel  
from typing import Literal

class TicketBase(BaseModel):  
    title:str
    description:str  
    status:Literal["Open","Resolved","Close","Canceled"]="Open"
    priority:Literal["High","Low","Medium"]  

class Ticket(TicketBase):  
    id:int  


class TicketCreate(TicketBase):  
    pass  



