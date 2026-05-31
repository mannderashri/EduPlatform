const tasks = JSON.parse(localStorage.getItem("tasks")) || [];
const tableBody = document.querySelector("#reportTable tbody");
const summaryText = document.querySelector("#summaryText");

let completed = 0;
let pending = 0;

tableBody.innerHTML = "";

tasks.forEach(task => {
    const statusLabel = task.progress >= 100 ? "Complete" : "Pending";

    if(task.progress >= 100) completed++;
    else pending++;

    const row = document.createElement("tr");
    row.innerHTML = `
        <td>${task.title || ""}</td>
        <td>${task.desc || ""}</td>
        <td>${task.assign || ""}</td>
        <td>
            <span class="status-label ${statusLabel.toLowerCase()}">${statusLabel}</span>
            <div class="progress-bar" style="margin-top:5px; background:#eee; border-radius:6px; overflow:hidden;">
                <div class="progress-fill" 
                     style="width:${task.progress || 0}%; 
                            background:#2575fc; 
                            height:15px; 
                            border-radius:6px;
                            text-align:center;
                            color:#fff;
                            line-height:15px;
                            font-size:0.8rem;">
                    ${task.progress || 0}%
                </div>
            </div>
        </td>
    `;
    tableBody.appendChild(row);
});

// ================= Logout Confirmation =================
const logoutBtn = document.getElementById("logoutBtn");
if (logoutBtn) {
  logoutBtn.addEventListener("click", function(e){
    e.preventDefault();
    const confirmLogout = confirm("Are you sure you want to logout?");
    if(confirmLogout){
      window.location.href = logoutBtn.href;
    }
  });
}

summaryText.innerHTML = `
    Total Tasks: ${tasks.length} | 
    Completed: ${completed} | 
    Pending: ${pending}
`;
