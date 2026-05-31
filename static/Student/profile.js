document.addEventListener('DOMContentLoaded', () => {

  // ================= Edit fields toggle =================
  document.querySelectorAll('.edit-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const target = btn.dataset.target;
      const display = document.getElementById(target + 'Display');
      const input = document.getElementById(target + 'Input');

      display.classList.toggle('hidden');
      input.classList.toggle('hidden');

      if (!input.classList.contains('hidden')) {
        // Set current value to input for editing
        input.value = display.textContent;
        input.focus();
      }
    });
  });

  // ================= Save profile changes =================
  document.getElementById('saveBtn').addEventListener('click', () => {
    ['name', 'email', 'phone', 'role', 'dept'].forEach(field => {
      const display = document.getElementById(field + 'Display');
      const input = document.getElementById(field + 'Input');

      if (!input.classList.contains('hidden')) {
        // ======= For Django backend: Send updated value to server here =======
        // Example: Use fetch/AJAX to update field in backend
        // fetch('/update-profile/', { method: 'POST', body: JSON.stringify({[field]: input.value}) })

        // Demo: Update frontend only (remove/comment when backend is ready)
        display.textContent = input.value.trim();
      }

      input.classList.add('hidden');
      display.classList.remove('hidden');
    });

    // Demo alert (remove/comment when backend integration is done)
    alert("Profile saved! (Demo only, backend integration pending)");
  });

  // ================= Profile picture preview =================
  const profilePic = document.getElementById('profilePic');
  const uploadPic = document.getElementById('uploadPic');

  uploadPic.addEventListener('change', e => {
    const file = e.target.files[0];
    if (file && file.type.startsWith('image/')) {
      const reader = new FileReader();
      reader.onload = () => { 
        profilePic.src = reader.result; 
        // ======= For Django backend: Upload image to server here =======
        // Example: Use fetch/AJAX or form submission to store image in backend
      };
      reader.readAsDataURL(file);
    } else {
      alert("Please select a valid image.");
    }
  });

  // ================= Logout confirmation =================
  const logoutBtn = document.getElementById("logoutBtn");
  if (logoutBtn) {
    logoutBtn.addEventListener("click", e => {
      e.preventDefault();
      if (confirm("Are you sure you want to logout?")) {
        window.location.href = logoutBtn.href;
      }
    });
  }

});
