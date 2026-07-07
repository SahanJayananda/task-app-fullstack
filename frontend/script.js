let currentTasks = [];
async function loadData() {
        const response = await fetch("http://127.0.0.1:8000/tasks");
        const data = await response.json();
        console.log(data);
        currentTasks = data.tasks;

        const taskList = document.getElementById("task-list");
        taskList.innerHTML = "";

        if (!response.ok) {
            taskList.innerHTML = `<li>${data.detail || "Failed to load tasks"}</li>`;
            return;
        }

        for (const task of data.tasks) {
            taskList.innerHTML += `<li>${task.text} - ${task.done ? "Done" : "Not Done"}
            <button onclick="markDone(${task.id})" ${task.done ? "disabled" : ""}>Done</button>
            <button onclick="deleteTask(${task.id})">Delete</button> 
            </li>`;
        }
       }
       loadData();

    async function addTask() {
        const input = document.getElementById("new-task");
        const text = input.value.trim();

        if (!text) {
            return;
        }

        const response = await fetch("http://127.0.0.1:8000/tasks", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ "text": text, "done": false })
        });

        if (!response.ok) {
            alert("Failed to add task. Make sure FastAPI server is running.");
            return;
        }

        input.value = "";
        loadData();
    }
    document.getElementById("add-task").addEventListener("click", addTask);

    async function deleteTask(id) {
        await fetch(`http://127.0.0.1:8000/tasks/${id}`, {
            method: "DELETE"
        });
        loadData();
    }

    async function markDone(id) {
        const task = currentTasks.find(t => t.id === id);
        await fetch(`http://127.0.0.1:8000/tasks/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({text: task.text, done: true })
        });
        loadData();
    }