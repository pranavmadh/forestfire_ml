from flask import Flask, request , render_template

app = Flask(__name__ , template_folder="template")

@app.route('/')
def index():
    return render_template("index.html")


@app.route('/greet/<name>')
def greet(name):
    return f"Hello {name}"

@app.route('/requests',methods=['GET','POST','PUT'])
def requests():
    if request.method == 'GET':
        return "You made a GET Request"
    elif request.method == 'POST':
        return "You made a POST Request"
    else:
        return "You made a PUT Request"

if __name__ == '__main__':
    app.run(host='0.0.0.0',debug=True)