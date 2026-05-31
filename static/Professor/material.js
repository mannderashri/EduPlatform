// ================= Material Management =================
const addBtn = document.getElementById('addMaterialBtn');
const titleInput = document.getElementById('title');
const descInput = document.getElementById('desc');
const fileInput = document.getElementById('fileInput');
const list = document.getElementById('materialList');

// Load from localStorage
let materials = JSON.parse(localStorage.getItem('materials')) || [];
renderMaterials();

// ================= Add Material =================
addBtn.addEventListener('click', () => {
  const title = titleInput.value.trim();
  const desc = descInput.value.trim();
  const file = fileInput.files[0];

  if (!title || !desc || !file)
    return alert("⚠️ Please fill all fields and select a file.");

  const reader = new FileReader();
  reader.onload = function (e) {
    materials.push({
      title,
      desc,
      fileData: e.target.result,
      fileName: file.name
    });

    localStorage.setItem('materials', JSON.stringify(materials));
    renderMaterials();

    // Reset form
    titleInput.value = '';
    descInput.value = '';
    fileInput.value = '';
  };
  reader.readAsDataURL(file);
});

// ================= Render Materials =================
function renderMaterials() {
  list.innerHTML = '';
  if (materials.length === 0) {
    list.innerHTML = `<p style="text-align:center; color:#777;">No materials uploaded yet.</p>`;
    return;
  }

  materials.forEach((mat, index) => {
    const li = document.createElement('li');
    li.classList.add('material-item');
    li.innerHTML = `
      <span class="title">${mat.title}</span>
      <span class="desc">${mat.desc}</span>
      <div class="actions">
        <a class="download" href="${mat.fileData}" download="${mat.fileName}">⬇️ Download</a>
        <button class="delete" data-index="${index}">🗑 Delete</button>
      </div>
    `;
    list.appendChild(li);
  });
}

// ================= Delete Material =================
list.addEventListener('click', (e) => {
  if (e.target.classList.contains('delete')) {
    const index = e.target.dataset.index;
    const confirmDelete = confirm("Are you sure you want to delete this material?");
    if (confirmDelete) {
      materials.splice(index, 1);
      localStorage.setItem('materials', JSON.stringify(materials));
      renderMaterials();
    }
  }
});

// ================= Logout Confirmation =================
const logoutBtn = document.getElementById("logoutBtn");
if (logoutBtn) {
  logoutBtn.addEventListener("click", e => {
    e.preventDefault();
    const confirmLogout = confirm("Are you sure you want to logout?");
    if (confirmLogout) {
      window.location.href = logoutBtn.href;
    }
  });
}

// ================= Navbar Dropdown Behavior =================
const allDetails = document.querySelectorAll("nav details");

// Close other dropdowns when one opens
allDetails.forEach(targetDetail => {
  targetDetail.addEventListener("toggle", () => {
    if (targetDetail.open) {
      allDetails.forEach(detail => {
        if (detail !== targetDetail && detail.open) {
          detail.open = false;
        }
      });
    }
  });
});

// ✅ Close dropdowns when clicking on any nav link
const allNavLinks = document.querySelectorAll("nav a");
allNavLinks.forEach(link => {
  link.addEventListener("click", () => {
    allDetails.forEach(detail => (detail.open = false));
  });
});

// ✅ Close dropdowns when clicking outside navbar
document.addEventListener("click", e => {
  const isClickInsideNavbar = e.target.closest("nav");
  if (!isClickInsideNavbar) {
    allDetails.forEach(detail => (detail.open = false));
  }
});

/* ================= Backend Integration (Django Ready) =================
TODO (Backend Team):
- Replace localStorage with Django REST API endpoints.
  • GET /api/materials/ → retrieve uploaded materials
  • POST /api/materials/ → upload new materials (multipart/form-data)
  • DELETE /api/materials/<id>/ → delete materials
- Use Django’s authentication system or JWT tokens for login/logout.
- Save: title, description, file, uploaded_by, timestamp.
====================================================================== */
