document.addEventListener("DOMContentLoaded", () => {
  // NAVBAR DROPDOWN CONTROL (keep behaviour, safe)
  const dropdowns = document.querySelectorAll("nav details");
  if (dropdowns && dropdowns.length) {
    dropdowns.forEach((d) => d.removeAttribute("open"));
    dropdowns.forEach((dropdown) => {
      dropdown.addEventListener("toggle", () => {
        if (dropdown.open) dropdowns.forEach((other) => { if (other !== dropdown) other.removeAttribute("open"); });
      });
    });
  }

  const form = document.getElementById("admitForm");
  if (!form) return; // nothing to attach to on pages without form

  // Ensure role field defaults to professor if present, but do not keep an interval running.
  const roleField = document.getElementById("role");
  if (roleField) {
    roleField.value = "professor";
    roleField.disabled = true;
  }

  // Let the form submit to backend; do not maintain client-side user lists or localStorage
  form.addEventListener("submit", () => {
    // no-op; Django handles create/update on server
  });

  // If update modal/form exists, avoid trying to manage client-side state; just ensure handlers don't error.
  const updateForm = document.getElementById("updateForm");
  if (updateForm) {
    updateForm.addEventListener("submit", (e) => {
      // Prevent JS from trying to sync any local data; allow server-side processing by letting form submit normally if configured.
    });
  }
});
