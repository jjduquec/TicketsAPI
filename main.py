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


@app.delete("/ticket/{id}",status_code=200) 
def delete_ticket(id:int): 
    for ticket in  ticketsDB: 
        if ticket.id == id:  
            ticketsDB.remove(ticket) 
            return {"message":"el ticket ha sido eliminado"} 
    raise HTTPException(status_code=404,detail="ticket no encontrado")  

@app.get("/ticket/{id}",status_code=200,response_model=Ticket) 
def get_ticket(id:int): 
    for ticket in ticketsDB:   
        if ticket.id==id:  
            return ticket
        
            
            
    raise HTTPException(status_code=404 , detail="Ticket no encontrado")

    

@app.get("/tickets") 
def get_allTickets(): 
    if len(ticketsDB)>0: 
        return {"tickets":ticketsDB} 
    else: 
        raise HTTPException(status_code=404,detail="No hay tickets registrados")
        

