from flask import Flask, render_template, request, redirect

app = Flask(__name__)

def read_tasks():
    try:
        with open("tasks.txt", "r") as f:
            return f.readlines()
    except:
        return []

def write_tasks(tasks):
    with open("tasks.txt", "w") as f:
        f.writelines(tasks)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form["task"]
        tasks = read_tasks()
        tasks.append(task + "\n")
        write_tasks(tasks)
        return redirect("/")

    tasks = read_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/delete/<int:id>")
def delete(id):
    tasks = read_tasks()
    tasks.pop(id)
    write_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
