from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expense.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Expense Model
class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)

# Home Page
@app.route("/")
def home():
    expenses = Expense.query.all()
    total = sum(exp.amount for exp in expenses)
    return render_template("index.html", expenses=expenses, total=total)

# Add Expense
@app.route("/add", methods=["GET", "POST"])
def add_expense():

    if request.method == "POST":

        title = request.form["title"]
        category = request.form["category"]
        amount = float(request.form["amount"])

        new_expense = Expense(
            title=title,
            category=category,
            amount=amount
        )

        db.session.add(new_expense)
        db.session.commit()

        return redirect("/")

    return render_template("add_expense.html")

# View Expenses
@app.route("/expenses")
def expenses():

    expenses = Expense.query.all()

    return render_template(
        "expenses.html",
        expenses=expenses
    )

# Delete Expense
@app.route("/delete/<int:id>")
def delete(id):

    expense = Expense.query.get_or_404(id)

    db.session.delete(expense)

    db.session.commit()

    return redirect("/expenses")


# Create Database
with app.app_context():
    db.create_all()

# Run App
if __name__ == "__main__":
    app.run(debug=True)