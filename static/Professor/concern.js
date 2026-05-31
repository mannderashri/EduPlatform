// ================= Concern Section =================
const concernSection = document.getElementById("concernSection");

// Example: Fetch from backend API (Django or REST API)
async function fetchConcerns() {
  try {
    const response = await fetch("/api/concerns/"); // 🔧 Django endpoint returning JSON
    if (!response.ok) throw new Error("Network error");

    const concerns = await response.json();
    renderConcerns(concerns);
  } catch (error) {
    console.error("Error fetching concerns:", error);
    concernSection.innerHTML =
      '<p style="color:#ff6b6b;">⚠️ Failed to load student concerns</p>';
  }
}

// Render concern cards dynamically
function renderConcerns(concerns) {
  concernSection.innerHTML = ""; // Clear old data
  concerns.forEach((c) => {
    const card = document.createElement("div");
    card.classList.add("concern-card");
    card.innerHTML = `
      <h3>${c.subject}</h3>
      <p>${c.message}</p>
      <span class="timestamp">${new Date(c.timestamp).toLocaleString()}</span>
    `;
    concernSection.appendChild(card);
  });
}

// ================= Logout Confirmation =================
const logoutBtn = document.getElementById("logoutBtn");
if (logoutBtn) {
  logoutBtn.addEventListener("click", function (e) {
    e.preventDefault();
    const confirmLogout = confirm("Are you sure you want to logout?");
    if (confirmLogout) window.location.href = logoutBtn.href;
  });
}

// ================= Navbar Dropdown Behavior =================
const allDetails = document.querySelectorAll("nav details");

// 🔒 Close all dropdowns on initial page load
window.addEventListener("DOMContentLoaded", () => {
  allDetails.forEach((detail) => (detail.open = false));
});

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

// ✅ Close dropdowns when clicking any nav link
const allNavLinks = document.querySelectorAll("nav a");
allNavLinks.forEach((link) => {
  link.addEventListener("click", () => {
    allDetails.forEach((detail) => (detail.open = false));
  });
});

// ✅ Close dropdowns when clicking outside
document.addEventListener("click", (e) => {
  const isClickInsideNavbar = e.target.closest("nav");
  if (!isClickInsideNavbar) {
    allDetails.forEach((detail) => (detail.open = false));
  }
});

// ================= Auto Fetch =================
fetchConcerns();

// Optional: Auto refresh every 30 seconds
setInterval(fetchConcerns, 30000);
