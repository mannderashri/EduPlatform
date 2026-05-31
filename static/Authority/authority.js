const cards = document.querySelectorAll('.card');

cards.forEach(card => {
  card.addEventListener('mouseenter', () => {
    card.style.transform = 'translateY(-5px) scale(1.05)';
  });
  card.addEventListener('mouseleave', () => {
    card.style.transform = 'translateY(0) scale(1)';
  });
});

// ================= Logout Confirmation =================
const logoutBtn = document.getElementById("logoutBtn");
if (logoutBtn) {
  logoutBtn.addEventListener("click", function(e){
    e.preventDefault(); // prevent default link
    const confirmLogout = confirm("Are you sure you want to logout?");
    if(confirmLogout){
      window.location.href = logoutBtn.href; // redirect to homepage
    }
  });
}
// Logout confirmation
// const logoutBtn = document.getElementById('logoutBtn');

// logoutBtn.addEventListener('click', function(event) {
//   event.preventDefault(); // Prevent immediate navigation
//   const confirmLogout = confirm("Are you sure you want to logout?");
//   if (confirmLogout) {
//     // Redirect to logout page if confirmed
//     window.location.href = logoutBtn.href;
//   }
// });
