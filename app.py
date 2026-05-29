
from flask import Flask, request, redirect

app = Flask(__name__)

# ================= REGISTER PAGE FIRST =================

@app.route('/')
def register_page():

    return '''
    <html>

    <head>

        <title>Register Page</title>

        <style>

            body{
                font-family:Arial;
                background:#111827;
                color:white;
                text-align:center;
                padding-top:50px;
            }

            .box{
                width:350px;
                margin:auto;
                padding:30px;
                background:#1e293b;
                border-radius:15px;
            }

            input{
                width:90%;
                padding:12px;
                margin:10px;
                border:none;
                border-radius:10px;
            }

            button{
                width:95%;
                padding:12px;
                border:none;
                background:#ec4899;
                color:white;
                border-radius:10px;
                cursor:pointer;
                font-size:16px;
            }

            button:hover{
                background:#8b5cf6;
            }

            a{
                color:pink;
                text-decoration:none;
            }

        </style>

    </head>

    <body>

        <div class="box">

            <h1>Register Form</h1>

            <form action="/register" method="POST">

                <input type="text"
                       name="name"
                       placeholder="Enter Name"
                       required><br>

                <input type="email"
                       name="email"
                       placeholder="Enter Email"
                       required><br>

                <input type="password"
                       name="password"
                       placeholder="Enter Password"
                       required><br>

                <button type="submit">
                    Register
                </button>

            </form>

        </div>

    </body>

    </html>
    '''


# ================= REGISTER SUCCESS =================

@app.route('/register', methods=['POST'])
def register():

    name = request.form['name']

    return f'''
    <html>

    <body style="font-family:Arial;
                 background:#111827;
                 color:white;
                 text-align:center;
                 padding-top:100px;">

        <h1>Registration Successful</h1>

        <h2>Welcome {name}</h2>

        <br>

        <a href="/login_page"
           style="color:pink;
                  font-size:20px;">
           Go To Login Page
        </a>

    </body>

    </html>
    '''


# ================= LOGIN PAGE =================

@app.route('/login_page')
def login_page():

    return '''
    <html>

    <head>

        <title>Login Page</title>

        <style>

            body{
                font-family:Arial;
                background:#111827;
                color:white;
                text-align:center;
                padding-top:50px;
            }

            .box{
                width:350px;
                margin:auto;
                padding:30px;
                background:#1e293b;
                border-radius:15px;
            }

            input{
                width:90%;
                padding:12px;
                margin:10px;
                border:none;
                border-radius:10px;
            }

            button{
                width:95%;
                padding:12px;
                border:none;
                background:#8b5cf6;
                color:white;
                border-radius:10px;
                cursor:pointer;
                font-size:16px;
            }

            button:hover{
                background:#ec4899;
            }

        </style>

    </head>

    <body>

        <div class="box">

            <h1>Login Form</h1>

            <form action="/login" method="POST">

                <input type="email"
                       name="email"
                       placeholder="Enter Email"
                       required><br>

                <input type="password"
                       name="password"
                       placeholder="Enter Password"
                       required><br>

                <button type="submit">
                    Login
                </button>

            </form>

        </div>

    </body>

    </html>
    '''


# ================= LOGIN SUCCESS =================

@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']

    return f'''
    <html>

    <body style="font-family:Arial;
                 background:#111827;
                 color:white;
                 text-align:center;
                 padding-top:100px;">

        <h1>Login Successful</h1>

        <h2>Welcome {email}</h2>

        <br><br>

        <form action="/logout" method="GET">

            <button style="padding:12px 25px;
                           border:none;
                           background:red;
                           color:white;
                           border-radius:10px;
                           cursor:pointer;
                           font-size:16px;">
                Logout
            </button>

        </form>

    </body>

    </html>
    '''


# ================= LOGOUT =================

@app.route('/logout')
def logout():

    return redirect('/')


# ================= RUN APP =================

if __name__ == '__main__':
    app.run(debug=True)

