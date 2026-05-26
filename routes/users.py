from fastapi import APIRouter, HTTPException
from database import get_connection
from schemas.user import UserResponse, UserCreate

router = APIRouter()

# GET - Call SP to get all users
@router.get("/users", response_model=list[UserResponse])
def get_users():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC sp_GetAllUsers")  # your SP name
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

# GET by ID - SP with parameter
@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC sp_GetUserById @id=?", (user_id,))  # passing param
        row = cursor.fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="User not found")
        columns = [col[0] for col in cursor.description]
        return dict(zip(columns, row))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

# POST - SP with multiple parameters
@router.post("/users", status_code=201)
def create_user(user: UserCreate):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "EXEC sp_CreateUser @name=?, @email=?, @password=?",
            (user.name, user.email, user.password)
        )
        conn.commit()
        return {"message": "User created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

# DELETE - SP with parameter
@router.delete("/users/{user_id}")
def delete_user(user_id: int):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC sp_DeleteUser @id=?", (user_id,))
        conn.commit()
        return {"message": "User deleted"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()