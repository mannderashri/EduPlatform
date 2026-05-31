// Logout confirmation
const logoutBtn = document.getElementById('logoutBtn');
if (logoutBtn) {
  logoutBtn.addEventListener('click', function(event) {
    event.preventDefault();
    const confirmLogout = confirm("Are you sure you want to logout?");
    if (confirmLogout) {
      window.location.href = logoutBtn.href;
    }
  });
}

// Get container for materials
const materialsList = document.getElementById('materialsList');

// Function to render materials dynamically
function renderMaterials(materials) {
  materialsList.innerHTML = ""; // Clear old content
  materials.forEach(material => {
    const card = document.createElement('div');
    card.className = "material-card";
    card.innerHTML = `
      <h3>${material.title}</h3>
      <p>${material.description}</p>
      <a href="${material.file_url}" target="_blank">Download</a>
      <span class="date">${material.date}</span>
    `;
    materialsList.appendChild(card);
  });
}

// Fetch materials from Django backend
fetch('http://your-django-api-url/materials/') // Replace with actual API URL
  .then(response => response.json())
  .then(data => {
    renderMaterials(data); // Render data from backend
  })
  .catch(error => {
    console.error('Error fetching materials:', error);
    materialsList.innerHTML = "<p style='color:#ff6b6b;'>Failed to load materials. Please try again later.</p>";
  });

