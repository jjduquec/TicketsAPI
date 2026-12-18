from fastapi import FastAPI , HTTPException
from models import TicketCreate,TicketBase

app=FastAPI() 

ticketsDB:list[TicketBase]=[]

@app.post("/ticket",status_code=201)
def create_Ticket(ticket:TicketCreate):  

    if ticket:  
        ticket.id=len(ticketsDB)+1 
        ticketsDB.append(ticket) 
        return {"message":"el ticket ha sido creado","ticket":ticket}
    else: 
        raise HTTPException(status_code=400,detail="Missing data,please check the information")



@app.get("/tickets") 
def get_allTickets(): 
    if len(ticketsDB)>0: 
        return {"tickets":ticketsDB} 
    else: 
        raise HTTPException(status_code=404,detail="There are not tickets registered")

