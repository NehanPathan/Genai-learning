let editableTask = null;
function addTask() {
  const taskInput = document.getElementById("taskInput");
  const taskText = taskInput.value.trim();
  if (taskText === "") return;
  if (editableTask) {
    editableTask.firstChild.textContent = taskText;
    editableTask = null;
  } else {
    const li = document.createElement("li");
    const taskTextNode = document.createTextNode(taskText);
    const editBtn = document.createElement("button");
    editBtn.textContent = "Edit";
    editBtn.className = "edit";
    editBtn.onclick = function () {
      editTask(li);
    };
    const delBtn = document.createElement("button");
    delBtn.textContent = "Delete";
    delBtn.className = "delete";
    delBtn.onclick = function () {
      deleteTask(li);
    };
    li.appendChild(taskTextNode);
    li.appendChild(editBtn);
    li.appendChild(delBtn);
    li.addEventListener("click", function () {
      li.classList.toggle("completed");
    });
    document.getElementById("taskList").appendChild(li);
  }
  taskInput.value = "";
}
function editTask(li) {
  editableTask = li;
  document.getElementById("taskInput").value = li.firstChild.textContent;
}
function deleteTask(li) {
  document.getElementById("taskList").removeChild(li);
}
