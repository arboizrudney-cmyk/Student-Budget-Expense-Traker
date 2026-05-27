from flask import Blueprint, request, jsonify
from db import get_db_connection

transactions = Blueprint('transactions', __name__)


# ADD TRANSACTION
@transactions.route('/add_transaction', methods=['POST'])
def add_transaction():

    data = request.json

    db = get_db_connection()
    cursor = db.cursor()

    sql = """
        INSERT INTO transactions
        (user_id, type, category, amount, trans_date, description)
        VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        data['user_id'],
        data['type'],
        data['category'],
        data['amount'],
        data['trans_date'],
        data['description']
    )

    try:

        cursor.execute(sql, values)
        db.commit()

        cursor.close()
        db.close()

        return jsonify({
            "message": "Transaction Added"
        })

    except Exception as e:

        cursor.close()
        db.close()

        return jsonify({
            "message": str(e)
        }), 500


# TOTALS
@transactions.route('/totals/<int:user_id>')
def totals(user_id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT
        SUM(CASE WHEN type='Income' THEN amount ELSE 0 END),
        SUM(CASE WHEN type='Expense' THEN amount ELSE 0 END)
        FROM transactions
        WHERE user_id=%s
    """, (user_id,))

    result = cursor.fetchone()

    cursor.close()
    db.close()

    income = result[0] or 0
    expense = result[1] or 0
    balance = income - expense

    return jsonify({
        "income": float(income),
        "expense": float(expense),
        "balance": float(balance)
    })