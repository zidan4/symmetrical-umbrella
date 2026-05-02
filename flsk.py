from flask import Flask, redirect, render_template, r, render_template, redirect, url_for, request, session, flash

app = Flask(__name__)
app.secret_key = "your_secret_key"

@app.route("/")
@app.route("/home")
def home():
  return render_template("home.html")

@app.route("/login")
def login():
   if request.method == "POST":
      username = request.form["username"]
      password = request.form["password"]
      if username == "admin" and password == "password":
         session["username"] = username
         return redirect(url_for("home"))
      else:
         flash("Invalid credentials. Please try again.")
   return render_template("login.html")



if __name__ == "__main__":
    app.run(debug=True)

