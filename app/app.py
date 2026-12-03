import flask
from flask import render_template, request

app = flask.Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/companions')
def companions():
    return render_template('companions.html')

@app.route('/route')
def route_planner():
    return render_template('route.html')

@app.route('/login' , methods=['GET', 'POST'])    ##tell flask to use this function for the /login route and allow both GET and POST requests
def login_page():                                 ##dufine the function that will handle the /login route
    if request.method == 'POST':                  ##check wether the vistor submite the form or not
        email = request.form['email']             ##read the failed value under email
        password = request.form['password']       ##read the failed value under password

        if not email or not password:             ##check either email or password is wrong
            return render_template('login.html', message="Please fill in all fields.")
        
        else:
            return render_template('route.html')
        
        return render_template(
        'login.html',
             message= "sign-in not set up yet"), 400                  ##return with message if both email and password are provided but sign in is not set up yet##
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True, port=5001)