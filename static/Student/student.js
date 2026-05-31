// Logout confirmation
const logoutBtn = document.getElementById('logoutBtn');

logoutBtn.addEventListener('click', function(event) {
  event.preventDefault(); // Prevent immediate navigation
  const confirmLogout = confirm("Are you sure you want to logout?");
  if (confirmLogout) {
    // Redirect to logout page if confirmed
    window.location.href = logoutBtn.href;
  }
});
