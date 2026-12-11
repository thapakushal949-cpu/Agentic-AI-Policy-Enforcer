from flask import Flask, render_template, request, jsonify
from policy_enforcer import PolicyEnforcer
import json
import os

app = Flask(__name__)
enforcer = PolicyEnforcer("policy_schema.json", "audit.log")

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/missions')
def missions():
    return render_template('missions.html')

@app.route('/agents')
def agents():
    return render_template('agents.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/policy')
def policy_page():
    with open('policy_schema.json', 'r') as f:
        policy_data = json.load(f)
    return render_template('policy.html', policy=json.dumps(policy_data, indent=4))

@app.route('/logs')
def logs_page():
    logs = []
    if os.path.exists('audit.log'):
        with open('audit.log', 'r') as f:
            logs = f.readlines()
    return render_template('logs.html', logs=logs)

@app.route('/evaluate', methods=['POST'])
def evaluate():
    data = request.json
    task_type = data.get('task_type')
    tool_name = data.get('tool_name')
    parameters = data.get('parameters', {})
    
    decision = enforcer.evaluate_request(task_type, tool_name, parameters)
    
    with open("audit.log", "r") as f:
        last_line = f.readlines()[-1]
        reason = json.loads(last_line)["reason"]
        
    return jsonify({"decision": decision, "reason": reason})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
