import streamlit as st
import mysql.connector
import re
from datetime import datetime

from Main import Main

# DB_CONFIG = {
#     'user': 'root',
#     'password': 'root',
#     'host': '127.0.0.1',
#     'database': 'mydatabase'
# }
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "face_db",
    "port": 3306
}



def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def create_users_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user1 (
            id INT AUTO_INCREMENT,
            username VARCHAR(50),
            password VARCHAR(255),
            date_of_birth DATE,
            mobile_number VARCHAR(10),
            PRIMARY KEY (id)
        )
    """)
    conn.commit()
    conn.close()

def sign_up():
    st.title("Sign Up")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")
    date_of_birth = st.date_input("Date of Birth")

    date_of_birth = datetime.combine(date_of_birth, datetime.min.time())

    mobile_number = st.text_input("Mobile Number")

    if st.button("Sign Up"):

        if not re.match(r"^\d{10}$", mobile_number):
            st.error("Invalid mobile number. Please enter a 10-digit number.")
            return


        if password != confirm_password:
            st.error("Passwords do not match")
            return

        if date_of_birth > datetime.now():
            st.error("Date of birth cannot be in the future")
            return

        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO user1 (username, password, date_of_birth, mobile_number) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (username, password, date_of_birth, mobile_number))
        conn.commit()
        conn.close()
        st.success("Account created successfully!")

# Login function
def login():
    st.title("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM user1 WHERE username = %s AND password = %s"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()
        conn.close()

        if result:
            st.session_state.logged_in = True
        else:
            st.error("Invalid username or password")

# Main app
def main():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    create_users_table()

    if not st.session_state.logged_in:
        page = st.selectbox("Select a page", ["Login", "Sign Up"])
        if page == "Login":
            login()
        elif page == "Sign Up":
            sign_up()
    else:
        Main()

if __name__ == "__main__":
    main()