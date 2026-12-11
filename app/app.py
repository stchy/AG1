import flask
import os
from functools import wraps
from dotenv import load_dotenv
from supabase import create_client
from flask import render_template, request, redirect, url_for, session
from datetime import date
import re
import secrets

load_dotenv()

app = flask.Flask(__name__)
app.secret_key = os.environ["FLASK_SECRET_KEY"]
SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_PUBLISHABLE_KEY = os.environ["SUPABASE_PUBLISHABLE_KEY"]

def get_supabase_client():
    return create_client(SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY)

def auth_error_message(error):
    return getattr(error, 'message', str(error))

def login_required(view):
    @wraps(view)
    def wrapped(*args,**kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login_page'))
        return view(*args, **kwargs)
    return wrapped

@app.route('/')
def start():
    return redirect(url_for('login_page'))

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/companions')
def companions():
   
    # check if the user is verified
    if not session.get('verified', False):

        return render_template('verification_required.html')

    # allow verified users to access Companion Finder
    return render_template('companions.html')

@app.route('/route')
def route_planner():
    return render_template('route.html')

@app.route('/messages')
def messages():

    if not session.get('verified'):
        return render_template(
            'verification_required.html'
        )
    return render_template('messages.html')

@app.route('/profile', methods=['GET','POST'])
def profile():
    #  account verification
    if request.method == 'POST':

        session['verified'] = True

        return redirect(url_for('profile'))

    # Retrieve personal information
    full_name = session.get('full_name', 'Not provided')
    date_of_birth = session.get('date_of_birth', 'Not provided')
    gender = session.get('gender', 'Not provided')

    # retrieve verification status
    verified = session.get('verified', False)

    return render_template(
                        'profile.html',
        full_name = full_name,
        date_of_birth=date_of_birth,
        gender=gender,
        verified=verified                 
    )

@app.route('/login' , methods=['GET', 'POST'])    ##tell flask to use this function for the /login route and allow both GET and POST requests
def login_page():                                 ##dufine the function that will handle the /login route
    if session.get('user_id'):                    ##check if the user is already logged in
        return redirect(url_for('home'))          ##if the user is already logged in, redirect to the home page
    if request.method == 'POST':                  ##check wether the vistor submite the form or not
        email = request.form['email'].strip().lower()             ##read the failed value under email
        password = request.form['password']       ##read the failed value under password

        if not email or not password:             ##check either email or password is wrong
            return render_template('login.html', message="Please fill in all fields.")
        
        try:
            response = get_supabase_client().auth.sign_in_with_password({
                'email': email,
                'password': password
            })
        except Exception as e:
            msg = auth_error_message(e)
            if "confirm" in msg.lower():
                return render_template('login.html', message="Please verify your email before logging in.")
            else:
                message = "Wrong email or password. Please try again."
                return render_template('login.html', message=message)
        
        user = response.user
        profile_data = user.user_metadata or {}
        
        session.clear()
        session['user_id'] = user.id
        session['email'] = user.email
        session['full_name'] = profile_data.get('full_name', 'Not provided')
        session['date_of_birth'] = profile_data.get('date_of_birth', 'Not provided')
        session['gender'] = profile_data.get('gender', 'Not provided')
        session['verified'] = profile_data.get('verified', False)
        
        return redirect(url_for('home'))
        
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
            
        #check passwords match
        if password != confirm_password:

            return render_template(
                'signup.html',
                message='Passwords do not match.',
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
            
        try:
            get_supabase_client().auth.sign_up({
                'email': email,
                'password': password,
                'options': {
                    'data': {
                        'full_name': full_name,
                        'date_of_birth': date_of_birth,
                        'gender': gender
                    }
                }
            })
        except Exception as e:
            return render_template(
                'signup.html',
                message=f'Error during sign-up: {auth_error_message(e)}',
                today=today
            ), 400
            
        return render_template(
            'login.html',
            message='Sign-up successful! Please log in.'
        )

    # display the sign-up page
    return render_template('signup.html', today=today)


if __name__ == '__main__':
    app.run(debug=True, port=5001)