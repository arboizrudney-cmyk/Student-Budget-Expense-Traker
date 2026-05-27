from flask import Blueprint, request, jsonify
from db import get_db_connection

auth = Blueprint('auth', __name__)

# SIGNUP
@auth.route('/signup', methods=['POST'])
def signup():

    data=request.json

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO users(fullname,email,password) VALUES(%s,%s,%s)",
        (
            data['fullname'],
            data['email'],
            data['password']
        )
    )

    db.commit()

    cursor.close()
    db.close()

    return jsonify({
        "message":"Account Created"
    })


# LOGIN
@auth.route('/login', methods=['POST'])
def login():

    data=request.json

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s",
        (data['email'], data['password'])
    )

    user = cursor.fetchone()

    cursor.close()
    db.close()

    if user:
        return jsonify({
            "success":True,
            "user_id":user[0],
            "fullname":user[1]
        })

    return jsonify({
        "success":False
    })