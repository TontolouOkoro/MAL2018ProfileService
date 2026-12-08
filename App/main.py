from fastapi import FastAPI
from fastapi import FastAPI, HTTPException
from App.database_connection import get_connection
from pydantic import BaseModel
from pydantic import BaseModel, Field
import requests


app = FastAPI()

class Profile(BaseModel):
    Username: str = Field(min_length=1)
    Email: str = Field(min_length=1)
    Passkey: str  = Field(min_length=1)
    User_Location: str | None = None
    Phone_Number: str | None = None
    Activity_Preference: str | None = None

class Update_Profile(BaseModel):
    Username: str = Field(min_length=1)
    Email: str = Field(min_length=1)
    Passkey: str  = Field(min_length=1)

@app.get("/")
def home():
    return {"message": "ProfileService is running!"}

@app.get("/dbtest")
def test_database():
    db_connection = get_connection()
    cursor = db_connection.cursor()
    cursor.execute("SELECT DB_NAME()")
    result = cursor.fetchone()
    cursor.close()
    db_connection.close()

    return {
        "message": "Database connection successful!",
        "database": result[0]
    }


#AUTHENTHICATOR API
@app.post("/profiles/Auth")
def authenticator(email: str, password: str):
    api_Url = "https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users"

    try:
        response = requests.post(
            api_Url,
            json={"email": email, "password": password},
            timeout=10
        )

        return{
            "Status:", response.status_code,
            "Response:", response.text
        }

    except requests.exceptions.RequestException as error:
        print(error)


#GET ALL USERS
@app.get("/profiles")
def test_profiles():
    db_connection = get_connection()
    cursor = db_connection.cursor()
    cursor.execute("EXEC CW2.GetAllUsers")
    rows = cursor.fetchall()
    profiles = []
    for row in rows:
        profiles.append({
            "User_id": row[0],
            "Username": row[1],
            "Email": row[2],
            "User_Location": row[4],
            "Phone_Number": row[5],
            "Activity_Preference": row[6]
        })
    cursor.close()
    db_connection.close()

    return profiles


#CREATE NEW USER
@app.post("/profiles")
def add_profile(profile: Profile):
    db_connection = get_connection()
    cursor = db_connection.cursor()
    cursor.execute(
        """EXEC CW2.AddUser
        @Username = ?,
        @Passkey = ?,
        @Email = ?,
        @User_Location = ?,
        @Phone_Number = ?,
        @Activity_Preference = ?
        """,
        (
        profile.Username,
        profile.Passkey,
        profile.Email,
        profile.User_Location,
        profile.Phone_Number,
        profile.Activity_Preference
        )
    )
    row = cursor.fetchone()
    new_user_id = row[0]
    db_connection.commit()
    cursor.close()
    db_connection.close()

    return {
        "message": "Profile created successfully",
        "User_id": new_user_id
    }

#UPDATE USER
@app.put("/profiles/{user_id}")
def update_profile(user_id: int, profile: Update_Profile):
    db_connection = get_connection()
    cursor = db_connection.cursor()
    try:
        cursor.execute(
        """EXEC CW2.UpdateUser @User_id = ?, @Username = ?, @Email = ?, @Passkey = ?""",
        (
            user_id,
            profile.Username,
            profile.Email,
            profile.Passkey
        )
        )
        db_connection.commit()
        return {
            "message": "Profile updated successfully",
            "User_id": user_id
        }

    except Exception as error:
        db_connection.rollback()

        if "Profile not found" in str(error):
            raise HTTPException(
                status_code=404,
                detail="Profile not found"
            )
    finally:
        cursor.close()
        db_connection.close()

#DELETE SELECTED USER
@app.delete("/profiles/{user_id}")
def delete_profile(user_id: int):
    db_connection = get_connection()
    cursor = db_connection.cursor()
    try:
        cursor.execute(
            "EXEC CW2.RemoveUser @User_id = ?",
            (user_id,)
        )
        db_connection.commit()
        return {
            "message": "Profile deleted successfully",
            "User_id": user_id
        }
    except Exception as error:
        db_connection.rollback()

        if "Profile not found" in str(error):
            raise HTTPException(
                status_code=404,
                detail="Profile not found"
            )
    finally:
        cursor.close()
        db_connection.close()
