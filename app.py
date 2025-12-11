from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def add(x, y):
    """Simple addition function"""
    return x + y


@app.route("/", methods=["GET"])
def index():
    """Main page"""
    return render_template("index.html")


@app.route("/hello", methods=["GET"])
def hello():
    """Return JSON message"""
    return jsonify({"message": "Hello, World!"})


@app.route("/add", methods=["GET"])
def add_endpoint():
    """Add two numbers from query parameters"""
    x = request.args.get("x", type=int, default=0)
    y = request.args.get("y", type=int, default=0)
    result = add(x, y)
    return jsonify({"x": x, "y": y, "result": result})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
