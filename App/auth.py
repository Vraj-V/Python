from flask import Blueprint, render_template, request,flash

auth = Blueprint("auth",__name__)

@auth.route("/login", methods=['GET', 'POST'])
def login():
    data = request.form
    print("Data: ", data)
    return render_template('Login.html', boolean=True)



@auth.route("/logout")
def logout():
    return "<h1> Logout </h1>"



@auth.route("/sign-up",methods=['GET', 'POST'])
@auth.route("/sign-up", methods=["GET", "POST"])
def sign_up():
    if request.method == "POST":
        email = request.form.get("email")
        firstName = request.form.get("firstName")
        password1 = request.form.get("password1")
        password2 = request.form.get("password2")

        if len(email) < 4:
            flash("Email must be greater than 3 characters.", category="error")
        elif len(firstName) < 2:
            flash("Name must be greater than 1 character.", category="error")
        elif password1 != password2:
            flash("Passwords do not match.", category="error")
        elif len(password1) < 5:
            flash("Password is too short.", category="error")
        else:
            flash("Created successfully.", category="success")
            print("Success data: " +email+ 'firstName : ' +firstName)

    return render_template("sign_up.html")