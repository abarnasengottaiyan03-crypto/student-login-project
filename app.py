from flask import Flask, render_template, request

app = Flask(__name__)

students = {
    "abarna": {"password": "1234", "name": "Abarna", "mark": 450, "percentage": "90%"},
    "siva": {"password": "1111", "name": "Siva", "mark": 420, "percentage": "84%"},
    "kavi": {"password": "2222", "name": "Kaviya", "mark": 400, "percentage": "96%"}
}

@app.route("/", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in students and students[username]["password"] == password:
            student = students[username]
            return render_template("dashboard.html", student=student)
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)

if __name__ == "__main__":
    app.run(debug=True)