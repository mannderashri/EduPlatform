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

// Tasks are now rendered by Django template - no fetch needed
