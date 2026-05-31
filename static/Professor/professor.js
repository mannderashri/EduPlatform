// ================= Card Hover =================
const cards = document.querySelectorAll(".card");
cards.forEach(card => {
  card.addEventListener("mouseenter", () => {
    card.style.transform = "scale(1.05)";
    card.style.transition = "transform 0.3s ease";
  });
  card.addEventListener("mouseleave", () => {
    card.style.transform = "scale(1)";
  });
});

// ================= Logout Confirmation =================
const logoutBtn = document.getElementById("logoutBtn");
if (logoutBtn) {
  logoutBtn.addEventListener("click", function (e) {
    e.preventDefault();
    if (confirm("Are you sure you want to logout?")) {
      window.location.href = logoutBtn.href;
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

// ================= Scroll Fade-In for Header Section =================
const header = document.querySelector("header");
if (header) {
  window.addEventListener("scroll", () => {
    header.style.opacity = window.scrollY > 50 ? "0.95" : "1";
  });
}

// ================= Dropdown Behavior (for <details> in Navbar) =================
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

// Close dropdowns when clicking on any nav link
const allNavLinks = document.querySelectorAll("nav a");
allNavLinks.forEach(link => {
  link.addEventListener("click", () => {
    allDetails.forEach(detail => (detail.open = false));
  });
});

// Close dropdowns when clicking outside navbar
document.addEventListener("click", e => {
  const isClickInsideNavbar = e.target.closest("nav");
  if (!isClickInsideNavbar) {
    allDetails.forEach(detail => (detail.open = false));
  }
});
