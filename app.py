from flask import Flask, request, render_template_string

app = Flask(__name__)

html_code = """
<!DOCTYPE html>
<html>
<head>
    <title>User Profile Card Generator</title>
    <style>
        body {
            font-family: Arial;
            background: linear-gradient(120deg, #6a11cb, #2575fc);
            text-align: center;
            color: white;
        }
        .container {
            margin-top: 50px;
        }
        input {
            padding: 10px;
            margin: 10px;
            width: 250px;
            border-radius: 5px;
            border: none;
        }
        button {
            padding: 10px 20px;
            background: #ff7b00;
            border: none;
            border-radius: 5px;
            color: white;
            cursor: pointer;
        }
        .card {
            margin-top: 30px;
            display: inline-block;
            padding: 20px;
            background: white;
            color: black;
            border-radius: 10px;
            width: 300px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
        }
        img {
            width: 100px;
            border-radius: 50%;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>User Profile Card Generator</h1>

    <form method="POST">
        <input type="text" name="name" placeholder="Enter Name" required><br>
        <input type="text" name="role" placeholder="Enter Role" required><br>
        <input type="text" name="email" placeholder="Enter Email" required><br>
        <input type="text" name="image" placeholder="Enter Image URL" required><br>
        <button type="submit">Generate Card</button>
    </form>

    {% if name %}
    <div class="card">
        <img src="{{ image }}" alt="Profile Image">
        <h2>{{ name }}</h2>
        <p><b>{{ role }}</b></p>
        <p>{{ email }}</p>
    </div>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        role = request.form["role"]
        email = request.form["email"]
        image = request.form["image"]

        return render_template_string(html_code, name=name, role=role, email=email, image=image)

    return render_template_string(html_code)

if __name__ == "__main__":
    app.run(debug=True)