document.addEventListener("DOMContentLoaded", () => {
  // NAVBAR DROPDOWN CONTROL (safe, non-intrusive)
  const dropdowns = document.querySelectorAll("nav details");
  if (dropdowns && dropdowns.length) {
    dropdowns.forEach((d) => d.removeAttribute("open"));
    dropdowns.forEach((dropdown) => {
      dropdown.addEventListener("toggle", () => {
        if (dropdown.open) {
          dropdowns.forEach((other) => { if (other !== dropdown) other.removeAttribute("open"); });
        }
      });
    });
  }

  // ADMISSION FORM: minimal, non-interfering client script
  const form = document.getElementById("admitForm");
  if (!form) return; // nothing to do on pages without the form

  // Allow default form submission to backend. Do not manage localStorage or build tables client-side.
  form.addEventListener("submit", () => {
    // no-op; Django handles submission server-side
  });

  // Optional UI fields: attach non-invasive listeners only if present
  const searchInput = document.getElementById("searchInput");
  const departmentFilter = document.getElementById("departmentFilter");
  if (searchInput && departmentFilter) {
    // Do not maintain client-side state. Just keep safe handlers that won't break if elements are missing.
    const noopFilter = () => { /* intentionally no client-side table rendering */ };
    searchInput.addEventListener("input", noopFilter);
    departmentFilter.addEventListener("change", noopFilter);
  }
});
