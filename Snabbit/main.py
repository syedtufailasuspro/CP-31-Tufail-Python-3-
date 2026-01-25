# 1. Database Connection
from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text
from pydantic import BaseModel


# One line to create engine
engine = create_engine("mysql+mysqlconnector://root:saadtuf29@localhost/machine_coding_db")

app = FastAPI()

@app.get("/search")
def search_users(country: str = None):
    # Use 'with' to auto-close the connection
    with engine.connect() as conn:
        if country:
            res = conn.execute(text("SELECT * FROM users WHERE country=:c"), {"c": country})
        else:
            res = conn.execute(text("SELECT * FROM users"))
        
        return res.mappings().all()

@app.get("/users/filter")
def fitler_users(country: str = None, name: str = None):
    
    with engine.connect() as conn:

        if country and name:
            query = text("Select * FROM users WHERE country = :c and name = :n")
            res = conn.execute(query, {"c":country, "n":name})
        elif country or name:
            query = text("Select * FROM users WHERE country = :val ") if country else text("Select * FROM users WHERE name = :val")
            res = conn.execute(query, {"val": country if country else name})
        else:
            raise HTTPException(status_code=400, detail="Not Enough Filters passed")


        return res.mappings().all()
    
@app.get("/stats/orders")
def fitler_users():
    
    with engine.connect() as conn:
        query = text("select sum(amount) as Revenue, count(*) as Total_Orders  from orders")
        res = conn.execute(query)
        return res.mappings().first()

@app.get("/user-orders/{user_id}")
def user_orders(user_id: int = None):
    
    if user_id:
        with engine.connect() as conn:
            query = text("Select u.name, o.* from users as u join orders as o on u.id = o.user_id where u.id = :uid")
            res = conn.execute(query, {"uid" : user_id})
    else:
        raise HTTPException(status_code=400, detail="missing argument")
        
    return res.mappings().all()



#insert
class CreateUser(BaseModel):
    name : str
    email: str
    country : str

@app.post("/users")
def create_user(user : CreateUser):
    with engine.connect() as conn:
        query = text("Insert into users values (:n, :e, :c);")
        res = conn.execute(query, {"n": user.name, "e": user.email, "c":user.country})

        conn.commit()

        return {"status" : "Done"} 


class UpdateEmail(BaseModel):
    email: str
#update
@app.put("/users/update-email/{user_id}")
def update_email(user_id: int, user_email: UpdateEmail):
    with engine.connect() as conn:
        query = text("Update users set email = :e where id = :id")
        res = conn.execute(query, {"e":user_email.email, "id": user_id})
    
        conn.commit()

    return {"status": "success"}


#delete
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    with engine.connect() as conn:
        
        order_check = conn.execute(
            text("SELECT COUNT(*) as count FROM orders WHERE user_id = :id"), 
            {"id": user_id}
        ).first()

        if order_check.count > 0:
            raise HTTPException(
                status_code=400, 
                detail=f"Cannot delete: User has {order_check.count} active orders."
            )

        
        result = conn.execute(
            text("DELETE FROM users WHERE id = :id"), 
            {"id": user_id}
        )
        conn.commit()

        
        if result.count == 0:
            raise HTTPException(status_code=404, detail="User not found in database.")

    return {"message": f"User {user_id} deleted successfully."}


    