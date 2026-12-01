let draggedTask = null;

document.querySelectorAll(".task[draggable='true']").forEach(task => {

    task.addEventListener("dragstart", () => {
        draggedTask = task;
        task.style.opacity = "0.5";
    });

    task.addEventListener("dragend", () => {
        task.style.opacity = "1";
        draggedTask = null;
    });

});

document.querySelectorAll(".kanban-column").forEach(column => {

    column.addEventListener("dragover", event => {
        event.preventDefault();
        column.style.backgroundColor = "#cbd5e1";
    });

    column.addEventListener("dragleave", () => {
        column.style.backgroundColor = "";
    });

    column.addEventListener("drop", async event => {
        event.preventDefault();
        column.style.backgroundColor = "";

        if (!draggedTask) return;

        const task = draggedTask;
        const columnId = column.dataset.columnId;
        const moveUrl = task.dataset.moveUrl;

        const csrfToken = document.querySelector(
            "[name=csrfmiddlewaretoken]"
        ).value;

        try {
            const response = await fetch(moveUrl, {
                method: "POST",
                headers: {
                    "X-CSRFToken": csrfToken,
                    "Content-Type": "application/x-www-form-urlencoded"
                },
                body: new URLSearchParams({
                    column_id: columnId
                })
            });

            if (response.ok) {
                window.location.reload();
            } else {
                alert("No se ha podido mover la tarea.");
            }

        } catch (error) {
            alert("Error de conexión.");
        }
    });

});