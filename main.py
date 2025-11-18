from flask import Flask, jsonify

app = Flask(__name__)
app.config["SECRET_KEY"] = 'senergy'

notes = [
    {"id": 1, "name"},
    {"id": 2, "name"}
]
@app.route('/api/get/<int:notes_index>')
def get_tasks(notes_index):
    return notes[notes_index]

@app.route('/api', methods=['GET'])
def get_tasks():
    return {"info": "Some info", "num": 56}

@app.route('/api/task', methods=['POST'])
def create_tasks():
    task = {'id': tasks[-1] + 1},
           {'title': request.json['title']}
    task.append(task)
    return jsonify({'task':task}), 201 

@app.route("/api/<int:task_id>", methods=["PUT"])
def put_tasks(task_id):
    tasks[tasks_id] = request.json['title']
    return tasks

@app.route('/api/get/<int:task_id>', methods=['DELETE'])
def del_tasks(task_id):
    del tasks[task_id]
    return tasks

if __name__ == "__main__":
    app.run(debug=True)