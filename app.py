from flask import Flask,request,url_for,session,Response,redirect

app =Flask(__name__)
app.secret_key = "sssss"

#homepage 

@app.route("/",methods=["GET","POST"])
def login():
    if request.method =="POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session["user"] = username #store in session
            return redirect(url_for("welcome"))  # Fixed: lowercase
        
        else:
            return Response("INVALID CREDENTIALS. TRY AGAIN", mimetype="text/plain")
        
    
    return '''
            <h2>Login Page</h2>
            <form method="POST">
            USERNAME: <input type="text" name="username"><br>
            PASSWORD: <input type="password" name="password"><br>
            <input type="submit" value="Login">
            </form>            
'''


#welcome page

@app.route("/welcome")  # Fixed: spelling
def welcome():
    if "user" in session:
        return f'''
        <h2>WELCOME, {session['user']}!</h2>
        <a href="{url_for('logout')}">Logout</a>
    '''   
    return redirect(url_for("login"))

#logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))