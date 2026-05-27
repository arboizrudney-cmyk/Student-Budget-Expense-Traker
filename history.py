from flask import Blueprint, jsonify, request
from db import get_db_connection

history = Blueprint('history', __name__)


# GET HISTORY
@history.route('/history/<int:user_id>')
def get_history(user_id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT
        id,
        type,
        category,
        amount,
        trans_date,
        description
        FROM transactions
        WHERE user_id=%s
        ORDER BY id DESC
    """, (user_id,))

    data = cursor.fetchall()

    cursor.close()
    db.close()

    history_data = []

    for row in data:
        history_data.append({
            "id": row[0],
            "type": row[1],
            "category": row[2],
            "amount": float(row[3]),
            "date": str(row[4]),
            "description": row[5]
        })

    return jsonify(history_data)


# DELETE TRANSACTION
@history.route('/delete/<int:id>', methods=['DELETE'])
def delete_transaction(id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id=%s",
        (id,)
    )

    db.commit()

    cursor.close()
    db.close()

    return jsonify({
        "message": "Deleted"
    })


# EDIT TRANSACTION
@history.route('/update/<int:id>', methods=['PUT'])
def update_transaction(id):

    data = request.json

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        UPDATE transactions
        SET
        type=%s,
        category=%s,
        amount=%s,
        trans_date=%s,
        description=%s
        WHERE id=%s
    """,(
        data['type'],
        data['category'],
        data['amount'],
        data['trans_date'],
        data['description'],
        id
    ))

    db.commit()

    cursor.close()
    db.close()

    return jsonify({
        "message":"Updated"
    })