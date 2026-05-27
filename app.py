from flask import Flask
from flask_cors import CORS
from routes.auth import auth
from routes.transactions import transactions
from routes.history import history

app = Flask(__name__)
CORS(app)

app.register_blueprint(auth)
app.register_blueprint(transactions)
app.register_blueprint(history)

@app.route('/')
def home():
    return "Student Budget API Running"

if __name__ == '__main__':
    app.run(debug=True)