
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Docker Login Page</title>

    <style>
        body {
            font-family: Arial;
            background: linear-gradient(135deg, #667eea, #764ba2);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .login-box {
            background: white;
            padding: 35px;
            width: 320px;
            border-radius: 12px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.2);
            text-align: center;
        }

        h2 {
            color: #333;
            margin-bottom: 25px;
        }

        input {
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            box-sizing: border-box;
            border: 1px solid #ccc;
            border-radius: 6px;
        }

        button {
            width: 100%;
            padding: 12px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
        }

        button:hover {
            background: #764ba2;
        }

        .message {
            margin-top: 15px;
            color: green;
        }

        .error {
            color: red;
        }
    </style>
</head>

<body>

    <div class="login-box">

        <h2>Login Page</h2>

        <form method="POST">

            <input type="text"
                   name="username"
                   placeholder="Enter Username"
                   required>

            <input type="password"
                   name="password"
                   placeholder="Enter Password"
                   required>

            <button type="submit">Login</button>

        </form>

        {% if message %}
            <p class="{{ status }}">{{ message }}</p>
        {% endif %}

    </div>

</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def login():

    message = ""
    status = ""

    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        if username == "admin" and password == "admin123":
            message = "Login Successful! Welcome Admin."
            status = "message"
        else:
            message = "Invalid Username or Password!"
            status = "error"

    return render_template_string(
        HTML,
        message=message,
        status=status
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
