
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import get_db_connection
from email_service import send_contact_email

app = FastAPI(title="Contact Form API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class ContactMessage(BaseModel):
    name: str
    email: str
    phone: str = ""
    subject: str = ""
    message: str


@app.get("/")
def home():
    return {"message": "Contact Form API is running!"}


@app.post("/contact")
def submit_contact(data: ContactMessage):

    connection = None
    cursor = None

    try:
        # Connect to Render PostgreSQL
        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO contact_messages
        (name, email, phone, subject, message)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id
        """

        values = (
            data.name,
            data.email,
            data.phone,
            data.subject,
            data.message
        )

        cursor.execute(query, values)

        record_id = cursor.fetchone()[0]
        connection.commit()

        print("Contact saved in PostgreSQL. Record ID:", record_id)

        # Send Gmail notification separately
        email_sent = False
        email_error_message = None

        try:
            send_contact_email(
                data.name,
                data.email,
                data.phone,
                data.subject,
                data.message
            )

            email_sent = True
            print("Gmail notification sent successfully!")

        except Exception as email_error:
            email_error_message = str(email_error)
            print("GMAIL ERROR:", repr(email_error))

        return {
            "success": True,
            "message": "Contact saved successfully!",
            "record_id": record_id,
            "email_sent": email_sent,
            "email_error": email_error_message
        }

    except Exception as error:
        print("DATABASE ERROR:", repr(error))

        if connection:
            connection.rollback()

        raise HTTPException(
            status_code=500,
            detail="Failed to save contact message."
        )

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()
