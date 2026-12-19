from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

# Complete Application Data State
data_store = {
    "current_view": "list",         # Displays 'list' or 'detail' workspace
    "selected_habit_id": 0,         # Tracking active habit card index
    "active_tab": "calendar",       # Sub-navigation views: 'calendar', 'analytics', 'focus'
    "habits": [
        {
            "name": "Get up early 🌅",
            "streak": 12,
            "completion_rate": 85,
            "history": [1, 2, 3, 4, 5, 8, 9, 10, 11],
            "weekly_data": [1, 1, 1, 1, 0, 1, 1]  # Sun-Sat tracking logic
        },
        {
            "name": "Workout 🏃‍♂️",
            "streak": 6,
            "completion_rate": 64,
            "history": [1, 3, 4, 6, 8, 9, 11, 13],
            "weekly_data": [0, 1, 1, 0, 1, 1, 0]
        }
    ]
}
@app.route('/')
def index():
    return render_template('index.html', data=data_store)

@app.route('/add_habit', methods=['POST'])
def add_habit():
    habit_name = request.form.get('habit_name')
    if habit_name:
        data_store["habits"].append({
            "name": habit_name,
            "streak": 0,
            "completion_rate": 0,
            "history": [],
            "weekly_data": [0, 0, 0, 0, 0, 0, 0]
        })
    return redirect(url_for('index'))

@app.route('/view_habit/<int:habit_id>')
def view_habit(habit_id):
    data_store["current_view"] = "detail"
    data_store["selected_habit_id"] = habit_id
    data_store["active_tab"] = "calendar"
    return redirect(url_for('index'))

@app.route('/change_tab/<tab_name>')
def change_tab(tab_name):
    data_store["active_tab"] = tab_name
    return redirect(url_for('index'))

@app.route('/toggle_calendar_day/<int:day>')
def toggle_calendar_day(day):
    habit = data_store["habits"][data_store["selected_habit_id"]]
    if day in habit["history"]:
        habit["history"].remove(day)
    else:
        habit["history"].append(day)
    
    # Recalculate completion rates dynamically based on a 14-day cycle
    total_days = 14
    habit["completion_rate"] = int((len(habit["history"]) / total_days) * 100)
    return redirect(url_for('index'))

@app.route('/go_back')
def go_back():
    data_store["current_view"] = "list"
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
