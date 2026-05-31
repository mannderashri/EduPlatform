document.addEventListener("DOMContentLoaded", () => {
  // NAVBAR DROPDOWN CONTROL (safe)
  const dropdowns = document.querySelectorAll("nav details");
  if (dropdowns && dropdowns.length) {
    dropdowns.forEach((d) => d.removeAttribute("open"));
    dropdowns.forEach((dropdown) => {
      dropdown.addEventListener("toggle", () => {
        if (dropdown.open) dropdowns.forEach((other) => { if (other !== dropdown) other.removeAttribute("open"); });
      });
    });
  }

  // Announcement UI: do not maintain a client-side announcements array or localStorage.
  const addBtn = document.getElementById("addAnnouncementBtn");
  const announcementForm = document.getElementById("announcementForm");

  // Prefer server-side submission. If there is an "Add" button and a form, clicking will submit the form.
  if (addBtn) {
    addBtn.addEventListener("click", (e) => {
      // If a form exists, use it to submit to server; otherwise do nothing (avoid client-only state).
      if (announcementForm) {
        // Allow default form submit; prefer POST to server. If button is not of type submit, call submit().
        const submitBtn = announcementForm.querySelector('button[type="submit"]');
        if (submitBtn) return; // form will be submitted normally if button is a submit
        announcementForm.submit();
      } else {
        // No server form: avoid managing announcements in-page; log instead so no UI break occurs
        console.warn("No announcement form present; skipping client-side announcement handling.");
      }
    });
  }

  // If a client-side list exists in templates, avoid manipulating it. Guard against missing elements.
});
