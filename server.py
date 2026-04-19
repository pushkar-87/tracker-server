from flask import Flask, request, jsonify

app = Flask(__name__)

latest_location = {}
command = "NONE"

@app.route('/update_location', methods=['POST'])
def update_location():
    global latest_location
    latest_location = request.json
    return {"status": "ok"}

@app.route('/get_location', methods=['GET'])
def get_location():
    return jsonify(latest_location)

@app.route('/set_command', methods=['POST'])
def set_command():
    global command
    command = request.json.get("cmd")
    return {"status": "command set"}

@app.route('/get_command', methods=['GET'])
def get_command():
    return {"cmd": command}


@app.route('/')
def home():
    return "Server is running"
app.run(host="0.0.0.0", port=5000)