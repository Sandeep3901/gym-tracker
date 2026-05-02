import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime

# 1. Tell Flask exactly where your 'app' folder is located
frontend_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'app')

# 2. Set up Flask to use that folder for static files (HTML, CSS, JS)
app = Flask(__name__, static_folder=frontend_folder, static_url_path='')
CORS(app)

# --- IN-MEMORY STATE ---
state = {
    "current_occupancy": 0,
    "max_capacity": 50,
    "total_entries_today": 0,
    "total_exits_today": 0,
    "peak_count_today": 0,
    "activity_log": []
}

def get_status_details(occupancy):
    percentage = (occupancy / state["max_capacity"]) * 100
    if percentage >= 80:
        return "High", "The gym is quite crowded right now — consider visiting later."
    elif percentage >= 40:
        return "Medium", "The gym is moderately busy, but there is still space."
    else:
        return "Low", "The gym is quiet right now — great time to visit!"

# --- FRONTEND ROUTE ---
@app.route('/')
def index():
    """This route serves your index.html when you visit http://127.0.0.1:5000"""
    return send_from_directory(app.static_folder, 'index.html')

# --- API ROUTES ---
@app.route('/api/status', methods=['GET'])
def get_status():
    level, message = get_status_details(state["current_occupancy"])
    percentage = (state["current_occupancy"] / state["max_capacity"]) * 100
    
    return jsonify({
        **state,
        "status_level": level,
        "status_message": message,
        "percentage": percentage
    })

@app.route('/api/entry', methods=['POST'])
def log_entry():
    data = request.json or {}
    member_name = data.get("member_name", "").strip()
    
    if not member_name:
        member_name = f"Member #{state['total_entries_today'] + 1}"

    if state["current_occupancy"] < state["max_capacity"]:
        state["current_occupancy"] += 1
        
    state["total_entries_today"] += 1
    if state["current_occupancy"] > state["peak_count_today"]:
        state["peak_count_today"] = state["current_occupancy"]

    timestamp = datetime.now().strftime("%I:%M:%S %p").lower()
    state["activity_log"].insert(0, {"name": member_name, "action": "entry", "time": timestamp})

    return get_status()

@app.route('/api/exit', methods=['POST'])
def log_exit():
    if state["current_occupancy"] > 0:
        data = request.json or {}
        member_name = data.get("member_name", "").strip()
        
        if not member_name:
            member_name = f"Member Exit"

        state["current_occupancy"] -= 1
        state["total_exits_today"] += 1

        timestamp = datetime.now().strftime("%I:%M:%S %p").lower()
        state["activity_log"].insert(0, {"name": member_name, "action": "exit", "time": timestamp})
    
    return get_status()

@app.route('/api/clear_logs', methods=['POST'])
def clear_logs():
    state["activity_log"] = []
    return get_status()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)