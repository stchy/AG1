import flask
from flask import render_template, request, redirect, url_for
from datetime import date
import re


app = flask.Flask(__name__)


@app.route('/')
def start():
    return redirect(url_for('login_page'))

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/companions')
def companions():
   
    return render_template('companions.html')

@app.route('/route')
def route_planner():
    return render_template('route.html')

@app.route('/messages')
def messages():
    return render_template('messages.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/login' , methods=['GET', 'POST'])    ##tell flask to use this function for the /login route and allow both GET and POST requests
def login_page():                                 ##dufine the function that will handle the /login route
    if request.method == 'POST':                  ##check wether the vistor submite the form or not
        email = request.form['email']             ##read the failed value under email
        password = request.form['password']       ##read the failed value under password

        if not email or not password:             ##check either email or password is wrong
            return render_template('login.html', message="Please fill in all fields.")
        
        else:
            return redirect(url_for('home'))
        
        return render_template(
        'login.html',
             message= "sign-in not set up yet"), 400                  ##return with message if both email and password are provided but sign in is not set up yet##
    return render_template('login.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():

    today = date.today()

    if request.method == 'POST':

        # Receive the information from the HTML form
        full_name = request.form.get('full_name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        date_of_birth = request.form.get('date_of_birth', '')
        gender = request.form.get('gender', '')

        # check if all fields are completed
        if not all([full_name, email, password,
                    confirm_password, date_of_birth, gender]):

            return render_template(
                'signup.html',
                message='Please complete all fields.',
                today=today
            ), 400

        # validate email format
        if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email):

            return render_template(
                'signup.html',
                message='Please enter a valid email address.',
                today=today
            ), 400

        # check password length
        if len(password) < 8:

            return render_template(
                'signup.html',
                message='Password must contain at least 8 characters.',
                today=today
            ), 400

        
        # validate date of birth
        try:
            birth_date = date.fromisoformat(date_of_birth)

        except ValueError:

            return render_template(
                'signup.html',
                message='Please enter a valid date of birth.',
                today=today
            ), 400

        # check if date of birth is in the future
        if birth_date > today:

            return render_template(
                'signup.html',
                message='Date of birth cannot be in the future.',
                today=today
            ), 400

        # validate gender
        if gender not in ['male', 'female']:

            return render_template(
                'signup.html',
                message='Please select a valid gender.',
                today=today
            ), 400

        return redirect(url_for('home'))

    # display the sign-up page
    return render_template('signup.html', today=today)


if __name__ == '__main__':
    app.run(debug=True, port=5001)