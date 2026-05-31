const roleCards = document.querySelectorAll(".role-card");
const container = document.querySelector(".container");

// Predefined mock profiles (for demo purpose)
const profiles = {
  professor: {
    name: "Dr. Rajesh Sharma",
    email: "rajesh.sharma@eduplatform.com",
    department: "Computer Science",
    subjects: ["Java", "Web Development", "Database Systems"]
  },
  student: {
    name: "Aman Patel",
    email: "aman.patel@eduplatform.com",
    course: "B.Sc. IT",
    year: "2nd Year"
  },
  authority: {
    name: "Admin Office",
    email: "authority@eduplatform.com",
    role: "Task Management & Monitoring"
  }
};

roleCards.forEach(card => {
  card.addEventListener("click", () => {
    if (!card.classList.contains("active")) {
      roleCards.forEach(c => c.classList.remove("active"));
      card.classList.add("active");
      container.classList.add("expanded");
    }
  });

  const backBtn = card.querySelector(".back-btn");
  backBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    card.classList.remove("active");
    container.classList.remove("expanded");
  });

  // Allow form to submit naturally - forms now have proper action and method
  const loginForm = card.querySelector(".login-form");
  if (loginForm) {
    loginForm.addEventListener("submit", (e) => {
      // Validate form before submission
      const username = loginForm.querySelector('input[name="username"]').value;
      const password = loginForm.querySelector('input[name="password"]').value;
      
      if (!username || !password) {
        e.preventDefault();
        alert('Please enter both username and password');
        return false;
      }
      // Let form submit to Django - no need to prevent default
      // Form will be handled by Django backend
    });
  }
});
