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

// ================= Navbar Dropdown Behavior =================
const allDetails = document.querySelectorAll("nav details");

// Close other dropdowns when one opens
allDetails.forEach((targetDetail) => {
  targetDetail.addEventListener("toggle", () => {
    if (targetDetail.open) {
      allDetails.forEach((detail) => {
        if (detail !== targetDetail && detail.open) detail.open = false;
      });
    }
  });
});

// ✅ Close dropdowns when clicking on any nav link
const allNavLinks = document.querySelectorAll("nav a");
allNavLinks.forEach((link) => {
  link.addEventListener("click", () => {
    allDetails.forEach((detail) => (detail.open = false));
  });
});

// ✅ Close dropdowns when clicking outside navbar
document.addEventListener("click", (e) => {
  const isClickInsideNavbar = e.target.closest("nav");
  if (!isClickInsideNavbar) {
    allDetails.forEach((detail) => (detail.open = false));
  }
});


