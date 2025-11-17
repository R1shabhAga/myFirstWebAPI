from flask import Flask
app = Flask(__name__)
@app.route('/add/<int:num>', methods=['GET'])
def add_10(num):
    return str(num + 10)

@app.route('/V2/<int:num1>/<int:num2>', methods = ["get"])
def addTwoNum(num1, num2):
    return str(num1 + num2)

if __name__ == '__main__':
    app.run(debug=True)