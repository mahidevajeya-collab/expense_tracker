from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mahimysql",
    database="expense_tracker_db"
)


@app.route("/", methods=["GET", "POST"])
def home():

    cursor = db.cursor()

    if request.method == "POST":

        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]

        sql = """
        INSERT INTO expenses (title, amount, category)
        VALUES (%s, %s, %s)
        """

        values = (title, amount, category)

        cursor.execute(sql, values)
        db.commit()

    cursor.execute("SELECT * FROM expenses")

    expenses = cursor.fetchall()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    total = cursor.fetchone()[0]

    cursor.close()

    return render_template("index.html", expenses=expenses , total = total)

@app.route("/delete/<int:id>")
def delete(id):

    cursor = db.cursor()

    sql = "DELETE FROM expenses WHERE id = %s"

    cursor.execute(sql,(id,))

    db.commit()

    cursor.close()

    return redirect("/") 

@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit(id):
    cursor = db.cursor()

    if request.method == "POST":

        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]

        sql = "UPDATE expenses SET title = %s , amount = %s , category = %s WHERE id = %s"

        values = (title , amount , category, id)

        cursor.execute(sql , values)

        db.commit()

        cursor.close()

        return redirect("/")

    sql = "SELECT * FROM expenses WHERE id = %s"

    cursor.execute(sql,(id,))

    expense = cursor.fetchone()

    cursor.close()

    return render_template("edit.html", expense=expense)

if __name__ == "__main__":
    app.run(debug=True , port=5001)