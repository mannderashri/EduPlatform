// Logout confirmation
const logoutBtn = document.getElementById('logoutBtn');
if (logoutBtn) {
  logoutBtn.addEventListener('click', function(event) {
    event.preventDefault();
    if (confirm("Are you sure you want to logout?")) {
      window.location.href = logoutBtn.href;
    }
  });
}

// Get DOM elements
const assignmentForm = document.getElementById("assignmentForm");
const msg = document.getElementById("msg");
const projectsSection = document.getElementById("projectsSection");

let projects = []; // Array to store project objects
let editIndex = null; // To track which project is being edited

// Function to display all projects
function renderProjects() {
  projectsSection.innerHTML = ""; // Clear previous cards
  projects.forEach((proj, index) => {
    const card = document.createElement("div");
    card.classList.add("project-card");
    card.innerHTML = `
      <h3>${proj.title}</h3>
      <p><strong>Department:</strong> ${proj.department}</p>
      <p>${proj.description}</p>
      <p><strong>File:</strong> ${proj.fileName}</p>
      <div class="card-buttons">
        <button class="update-btn">Update</button>
        <button class="delete-btn">Delete</button>
      </div>
    `;
    
    // Delete button
    card.querySelector(".delete-btn").addEventListener("click", () => {
      projects.splice(index, 1);
      renderProjects();
      msg.textContent = "Project deleted successfully!";
      msg.style.color = "red";
    });
    
    // Update button
    card.querySelector(".update-btn").addEventListener("click", () => {
      document.getElementById("title").value = proj.title;
      document.getElementById("description").value = proj.description;
      document.getElementById("updateDept").value = proj.department;
      editIndex = index;
      msg.textContent = "Editing project: " + proj.title;
      msg.style.color = "#ffeb3b";
    });

    projectsSection.appendChild(card);
  });
}

// Handle form submission
assignmentForm.addEventListener("submit", function(e) {
  e.preventDefault();

  const title = document.getElementById("title").value;
  const description = document.getElementById("description").value;
  const department = document.getElementById("updateDept").value;
  const fileInput = document.getElementById("file");

  if (fileInput.files.length === 0 && editIndex === null) {
    msg.textContent = "Please select a project file.";
    msg.style.color = "red";
    return;
  }

  const fileName = fileInput.files.length > 0 ? fileInput.files[0].name : projects[editIndex].fileName;

  const projectObj = { title, description, department, fileName };

  if (editIndex !== null) {
    projects[editIndex] = projectObj;
    editIndex = null;
    msg.textContent = "Project updated successfully!";
    msg.style.color = "green";
  } else {
    projects.push(projectObj);
    msg.textContent = "Project submitted successfully!";
    msg.style.color = "green";
  }

  assignmentForm.reset();
  renderProjects();
});
