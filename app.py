from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


tasks = ["Learn Flask", "Build an App", "Drink Coffee"]

@app.route('/')
def index():
    # This sends our list of tasks to the HTML file
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    # Get the task from the form input
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)