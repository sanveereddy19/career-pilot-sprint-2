// ---------- 1. Smooth Navigation ----------
document.querySelectorAll(".navbar a").forEach((link) => {
    link.addEventListener("click", function (e) {
        e.preventDefault();

        const targetId = this.getAttribute("href");
        const targetSection = document.querySelector(targetId);

        if (targetSection) {
            targetSection.scrollIntoView({
                behavior: "smooth",
            });
        }
    });
});


// ---------- 2. Student Profile ----------
const createProfileBtn = document.getElementById("createProfileBtn");
const profileDisplay = document.getElementById("profileDisplay");

function createProfile() {
    // Read values from the form
    const name = document.getElementById("studentName").value;
    const roll = document.getElementById("rollNumber").value;
    const branch = document.getElementById("branch").value;
    const year = document.getElementById("year").value;
    const goal = document.getElementById("careerGoal").value;

    // Validation
    if (!name || !roll) {
        alert("Please enter at least your name and roll number");
        return;
    }

    // Display profile
    profileDisplay.innerHTML = `
        <div class="task-card">
            <div>
                <h4>${name} (${roll})</h4>
                <p>${branch} - Year ${year}</p>
                <p>Goal: ${goal}</p>
            </div>
        </div>
    `;

    // Reset form
    document.getElementById("profileForm").reset();
}

if (createProfileBtn) {
    createProfileBtn.addEventListener("click", createProfile);
}


// ---------- 3. Task Manager ----------
const addTaskBtn = document.getElementById("addTaskBtn");
const taskList = document.getElementById("taskList");

function addTask() {
    const title = document.getElementById("taskTitle").value;
    const date = document.getElementById("taskDueDate").value;

    if (!title || !date) {
        alert("Please enter task title and due date");
        return;
    }

    // Create task card
    const taskCard = document.createElement("div");
    taskCard.className = "task-card";

    taskCard.innerHTML = `
        <div>
            <h4>${title}</h4>
            <p>Due Date: ${date}</p>
        </div>
        <span class="status-badge status-pending">Pending</span>
    `;

    // Toggle status
    const badge = taskCard.querySelector(".status-badge");
    badge.addEventListener("click", () => {
        toggleTaskStatus(badge);
    });

    taskList.appendChild(taskCard);

    // Clear inputs
    document.getElementById("taskTitle").value = "";
    document.getElementById("taskDueDate").value = "";
}

function toggleTaskStatus(badge) {
    if (badge.classList.contains("status-pending")) {
        badge.classList.remove("status-pending");
        badge.classList.add("status-completed");
        badge.textContent = "Completed";
    } else {
        badge.classList.remove("status-completed");
        badge.classList.add("status-pending");
        badge.textContent = "Pending";
    }
}

if (addTaskBtn) {
    addTaskBtn.addEventListener("click", addTask);
}


// ---------- 4. Coding Practice Tracker ----------
const addProblemBtn = document.getElementById("addProblemBtn");
const problemTableBody = document.getElementById("problemTableBody");

function addProblem() {
    const title = document.getElementById("problemTitle").value;
    const platform = document.getElementById("platformInput").value;
    const difficulty = document.getElementById("difficultySelect").value;
    const status = document.getElementById("statusSelect").value;

    if (!title || !platform) {
        alert("Please enter problem title and platform");
        return;
    }

    // Create table row
    const row = document.createElement("tr");

    row.innerHTML = `
        <td>${title}</td>
        <td>${platform}</td>
        <td>${difficulty}</td>
        <td>${status}</td>
    `;

    problemTableBody.appendChild(row);

    // Clear inputs
    document.getElementById("problemTitle").value = "";
    document.getElementById("platformInput").value = "";
}

if (addProblemBtn) {
    addProblemBtn.addEventListener("click", addProblem);
}