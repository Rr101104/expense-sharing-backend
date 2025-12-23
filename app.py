from flask import Flask
from routes.user_routes import user_bp
from routes.group_routes import group_bp
from routes.expense_routes import expense_bp
from routes.settlement_routes import settlement_bp

app = Flask(__name__)

app.register_blueprint(user_bp)
app.register_blueprint(group_bp)
app.register_blueprint(expense_bp)
app.register_blueprint(settlement_bp)

if __name__ == "__main__":
    app.run(debug=True)
