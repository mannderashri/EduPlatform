document.addEventListener("DOMContentLoaded", () => {
  /* =============================================================
     👥 USER MANAGEMENT SYSTEM (Frontend + LocalStorage)
     -------------------------------------------------------------
     🔧 BACKEND NOTE (For Integration Team)
     Currently uses localStorage. Replace with API endpoints later.
  ============================================================= */

  const admitForm = document.getElementById("admitForm");
  const usersTable = document.getElementById("usersTable").querySelector("tbody");
  const roleFilter = document.getElementById("roleFilter");
  const departmentFilter = document.getElementById("departmentFilter");
  const searchInput = document.getElementById("searchInput");

  // ========== Local Storage (Temporary) ==========
  let users = JSON.parse(localStorage.getItem("users")) || [];
  let editIndex = null;

  // ========== Render Users ==========
  function renderUsers() {
    usersTable.innerHTML = "";

    const filtered = users.filter(user => {
      const roleMatch =
        roleFilter.value === "all" ||
        user.role.toLowerCase() === roleFilter.value.toLowerCase();
      const deptMatch =
        departmentFilter.value === "all" ||
        user.department.toLowerCase() === departmentFilter.value.toLowerCase();
      const searchText = searchInput.value.toLowerCase();
      const searchMatch =
        user.name.toLowerCase().includes(searchText) ||
        user.email.toLowerCase().includes(searchText);
      return roleMatch && deptMatch && searchMatch;
    });

    if (filtered.length === 0) {
      usersTable.innerHTML = `<tr><td colspan="6">No matching users found</td></tr>`;
      return;
    }

    filtered.forEach((user, index) => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${user.name}</td>
        <td>${user.role}</td>
        <td>${user.department}</td>
        <td>${user.email}</td>
        <td><button class="update-btn" data-index="${index}">Update</button></td>
        <td><button class="delete-btn" data-index="${index}">Remove</button></td>
      `;
      usersTable.appendChild(row);
    });
  }

  // ========== Add New User ==========
  admitForm.addEventListener("submit", e => {
    e.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const role = document.getElementById("role").value.trim();
    const department = document.getElementById("department").value.trim();
    const password = document.getElementById("password").value.trim();

    if (!name || !email || !role || !department || !password) {
      alert("Please fill all fields.");
      return;
    }

    const newUser = { name, email, role, department, password };

    if (editIndex !== null) {
      // 🔧 Replace with PUT /api/users/<id>
      users[editIndex] = newUser;
      editIndex = null;
    } else {
      // 🔧 Replace with POST /api/users/
      users.push(newUser);
    }

    localStorage.setItem("users", JSON.stringify(users));
    admitForm.reset();
    renderUsers();
  });

  // ========== Update & Delete Buttons ==========
  usersTable.addEventListener("click", e => {
    const index = e.target.dataset.index;

    if (e.target.classList.contains("delete-btn")) {
      if (confirm("Are you sure you want to remove this user?")) {
        // 🔧 Replace with DELETE /api/users/<id>
        users.splice(index, 1);
        localStorage.setItem("users", JSON.stringify(users));
        renderUsers();
      }
    }

    if (e.target.classList.contains("update-btn")) {
      openUpdate(index);
    }
  });

  // ========== Update Modal ==========
  function openUpdate(index) {
    const modal = document.getElementById("updateModal");
    const user = users[index];
    modal.style.display = "flex";
    document.getElementById("updateId").value = index;
    document.getElementById("updateName").value = user.name;
    document.getElementById("updateEmail").value = user.email;
    document.getElementById("updateDept").value = user.department;
  }

  function closeUpdate() {
    document.getElementById("updateModal").style.display = "none";
  }

  document.getElementById("updateForm").addEventListener("submit", e => {
    e.preventDefault();
    const index = document.getElementById("updateId").value;
    users[index].name = document.getElementById("updateName").value.trim();
    users[index].email = document.getElementById("updateEmail").value.trim();
    users[index].department = document.getElementById("updateDept").value.trim();

    localStorage.setItem("users", JSON.stringify(users));
    closeUpdate();
    renderUsers();
  });

  document.getElementById("closeModalBtn")?.addEventListener("click", closeUpdate);

  // ========== Logout Confirmation ==========
  const logoutBtn = document.getElementById("logoutBtn");
  if (logoutBtn) {
    logoutBtn.addEventListener("click", e => {
      e.preventDefault();
      if (confirm("Are you sure you want to logout?")) {
        window.location.href = logoutBtn.href;
      }
    });
  }

  // ========== Navbar Dropdown Behavior ==========
  const allDetails = document.querySelectorAll("nav details");

  allDetails.forEach(targetDetail => {
    targetDetail.addEventListener("toggle", () => {
      if (targetDetail.open) {
        allDetails.forEach(detail => {
          if (detail !== targetDetail && detail.open) detail.open = false;
        });
      }
    });
  });

  // ✅ Close dropdowns on nav link click
  document.querySelectorAll("nav a").forEach(link => {
    link.addEventListener("click", () => {
      allDetails.forEach(detail => (detail.open = false));
    });
  });

  // ✅ Close dropdowns when clicking outside navbar
  document.addEventListener("click", e => {
    if (!e.target.closest("nav")) {
      allDetails.forEach(detail => (detail.open = false));
    }
  });

  // ========== Filter Listeners ==========
  roleFilter.addEventListener("change", renderUsers);
  departmentFilter.addEventListener("change", renderUsers);
  searchInput.addEventListener("input", renderUsers);

  // ========== Initial Load ==========
  renderUsers();
});
