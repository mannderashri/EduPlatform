document.addEventListener('DOMContentLoaded', () => {
  // --- Elements (defensive) ---
  const departmentSelect = document.getElementById('departmentSelect');
  const taskTableBody = document.querySelector('#taskTable tbody');
  const nav = document.querySelector('nav');

  // --- Debug helper (remove if you want) ---
  const debug = (msg, ...args) => {
    // comment out next line to silence debug logs
    console.debug('[tasks.js]', msg, ...args);
  };

  debug('DOM loaded');

  // ================= Sample Tasks (Temporary) =================
  // Comment out once backend API is ready
  /*
  let tasks = [
    { assignment: "Assignment 1", department: "Computer Science", submittedOn: "2025-10-10" },
    { assignment: "Assignment 2", department: "Information Technology", submittedOn: "2025-10-09" },
    { assignment: "Assignment 3", department: "Computer Science", submittedOn: "2025-10-08" },
  ];
  */

  // ================= Render Tasks =================
  function renderTasks(selectedDept) {
    if (!taskTableBody) {
      debug('No #taskTable tbody found — skipping renderTasks');
      return;
    }

    taskTableBody.innerHTML = '';

    // TODO: Replace this block with an actual API call to your backend
    /*
    fetch(`/api/tasks/?department=${selectedDept}`)
      .then(res => res.json())
      .then(data => {
         // render rows from data
      })
      .catch(err => console.error(err));
    */

    // Temporary placeholder (uncomment if using sample tasks)
    /*
    const filtered = tasks.filter(t => t.department === selectedDept);
    filtered.forEach(task => {
      const row = document.createElement('tr');
      row.innerHTML = `<td>${task.assignment}</td><td>${task.department}</td><td>${task.submittedOn}</td>`;
      taskTableBody.appendChild(row);
    });
    */
  }

  // ================= Department Change =================
  if (departmentSelect) {
    departmentSelect.addEventListener('change', (e) => {
      const dept = e.target.value;
      debug('department changed to', dept);
      if (dept !== "") renderTasks(dept);
    });
  } else {
    debug('#departmentSelect not found');
  }

  // ================= Logout Confirmation =================
  const logoutBtn = document.getElementById("logoutBtn");
  if (logoutBtn) {
    logoutBtn.addEventListener("click", e => {
      e.preventDefault();
      if (confirm("Are you sure you want to logout?")) {
        window.location.href = logoutBtn.href;
      }
    });
  }

  // ================= Close dropdowns when clicking any nav link =================
  // This supports several common patterns:
  // 1) <details> dropdowns (we close by setting detail.open = false)
  // 2) submenu elements (e.g., <ul class="submenu"> shown/hidden by adding/removing .show)
  // 3) bootstrap-like .dropdown-menu.show toggles
  const allDetails = document.querySelectorAll('nav details');
  const submenuSelectors = ['nav .submenu', 'nav .dropdown-menu', 'nav .menu']; // add other patterns if you use them

  // Helper to close all dropdown styles
  function closeAllNavDropdowns() {
    // close <details>
    allDetails.forEach(d => {
      if (d.open) {
        d.open = false;
        debug('Closed <details>');
      }
    });

    // remove "show" class from common submenu selectors
    submenuSelectors.forEach(sel => {
      document.querySelectorAll(sel).forEach(menu => {
        if (menu.classList.contains('show')) {
          menu.classList.remove('show');
          debug('Removed .show from', sel, menu);
        }
        // also hide inline style display:block (if used)
        if (menu.style && menu.style.display === 'block') {
          menu.style.display = 'none';
          debug('Hid inline display for', menu);
        }
      });
    });

    // also hide elements explicitly shown via display block under nav (e.g., .submenu)
    document.querySelectorAll('nav .submenu').forEach(sm => {
      if (getComputedStyle(sm).display !== 'none') {
        sm.style.display = 'none';
        debug('Hid nav .submenu inline style');
      }
    });
  }

  // Close dropdowns when clicking any nav link
  // Use a broad selector that matches your HTML
  const navLinks = document.querySelectorAll('nav a, nav details summary, nav button');
  if (navLinks.length === 0) {
    debug('No nav links found with selector "nav a, nav details summary, nav button"');
  }
  navLinks.forEach(link => {
    link.addEventListener('click', () => {
      debug('Nav link clicked, closing dropdowns');
      closeAllNavDropdowns();
    });
  });

  // Close dropdowns when clicking outside the nav
  document.addEventListener('click', (e) => {
    const isInside = e.target.closest('nav');
    if (!isInside) {
      closeAllNavDropdowns();
    }
  });

  // Optional: Close dropdowns on ESC key
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeAllNavDropdowns();
  });

  // ================= Initial Render (Optional) =================
  // renderTasks(departmentSelect ? departmentSelect.value : '');
});
