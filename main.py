from fastapi import FastAPI , HTTPException
from models import TicketCreate,Ticket

app=FastAPI() 

ticketsDB:list[Ticket]=[]

@app.post("/ticket",status_code=201)
def create_Ticket(ticket:TicketCreate):  

   id=len(ticketsDB)+1 
   new_ticket=Ticket(id=id,**ticket.model_dump()) 
   ticketsDB.append(new_ticket) 
   return {"message":"El ticket se ha creado","ticket":new_ticket}



@app.get("/tickets") 
def get_allTickets(): 
    if len(ticketsDB)>0: 
        return {"tickets":ticketsDB} 
    else: 
        return {"message":"No se han registrado tickets nuevos"}
        

