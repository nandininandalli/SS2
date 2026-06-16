from flask import Flask, render_template, request, jsonify
from model import group_users

app = Flask(__name__)


users = []
teams = {}
tasks = {}
projects = {}
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add_user', methods=['POST'])
def add_user():
    data = request.get_json()
    users.append(data)
    return jsonify({'message': 'User added'})

@app.route('/form_teams')
def form_teams():
    global teams
    teams.clear()
    teams.update(group_users(users))
    print("Teams formed:", teams)
    return jsonify(teams)

@app.route('/get_teams')
def get_teams():
    return jsonify(teams)

@app.route('/add_task', methods=['POST'])
def add_task():
    data = request.get_json()
    team = data['team']
    user = data['user']
    task = data['task']

    key = f"{team}-{user}"

    if key not in tasks:
        tasks[key] = []

    tasks[key].append({
    'task': task,
    'done': False,
    'completed_by': ''
})

    return jsonify({'message': 'Task added'})


@app.route('/get_tasks')
def get_tasks():
    return jsonify(tasks)

@app.route('/toggle_task', methods=['POST'])
def toggle_task():
    data = request.get_json()

    key = data.get('key')
    index = data.get('index')
    user = data.get('user')

    if key in tasks:
        if 0 <= index < len(tasks[key]):
            tasks[key][index]['done'] = True
            tasks[key][index]['completed_by'] = user

    return jsonify({'message': 'Task updated'})

@app.route('/create_project', methods=['POST'])
def create_project():
    data = request.get_json()
    team = data['team']
    title = data['title']
    objective = data['objective']

    projects[team] = {
        'title': title,
        'objective': objective
    }

    return jsonify({'message': 'Project created'})
@app.route('/get_projects')
def get_projects():
    return jsonify(projects)
 


@app.route('/complete_project', methods=['POST'])
def complete_project():
    data = request.get_json()
    team = data.get('team')

    print("Completing:", team)

    if team in projects:
        del projects[team]

    # remove tasks of that team
    keys = list(tasks.keys())
    for key in keys:
        if key.startswith(team):
            del tasks[key]

    return jsonify({'status': 'success'})
if __name__ == "__main__":
    app.run(debug=True)