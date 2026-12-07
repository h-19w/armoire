/* =====================================================================
   Amoire — client-side validation
   Convenience only. Every rule here is enforced again on the server and in
   the database; this file exists so the user sees the problem before the
   round trip, which is what requirement 4 asks for.
   ===================================================================== */

(function () {
  "use strict";

  const MAX_IMAGE_BYTES = 5 * 1024 * 1024;
  const ALLOWED = ["image/jpeg", "image/png", "image/webp"];

  function fieldError(field, message) {
    // remove the previous message for this field
    const existing = field.parentNode.querySelector(".field-error");
    if (existing) existing.remove();

    const note = document.createElement("small");
    note.className = "field-error";
    note.setAttribute("role", "alert");
    note.textContent = message;
    field.parentNode.appendChild(note);

    field.setAttribute("aria-invalid", "true");
    field.classList.add("is-invalid");
  }

  function clearError(field) {
    const existing = field.parentNode.querySelector(".field-error");
    if (existing) existing.remove();
    field.removeAttribute("aria-invalid");
    field.classList.remove("is-invalid");
  }

  function validateField(field) {
    clearError(field);

    if (field.type === "file") {
      const file = field.files && field.files[0];
      // the input is transparent inside the drop zone, so the browser's own
      // "please select a file" bubble has nowhere to appear: say it ourselves
      if (!file) {
        if (field.required) {
          fieldError(field, "Choose a photo.");
          return false;
        }
        return true;
      }
      // a file can arrive with no MIME type at all (some exports and renamed
      // files), so the extension decides when the type is missing
      const byType = ALLOWED.includes(file.type);
      const byName = !file.type && /\.(jpe?g|png|webp)$/i.test(file.name || "");
      if (!byType && !byName) {
        fieldError(field, /\.heic$/i.test(file.name || "")
          ? "iPhone photos are HEIC. Take a screenshot, or export the photo as JPG."
          : "Use a JPG, PNG or WebP image.");
        return false;
      }
      if (file.size > MAX_IMAGE_BYTES) {
        fieldError(field, "That image is larger than 5 MB.");
        return false;
      }
      return true;
    }

    if (field.tagName === "SELECT") {
      if (field.required && !field.value) {
        fieldError(field, "Choose an option.");
        return false;
      }
      return true;
    }

    const value = (field.value || "").trim();

    if (field.required && !value) {
      fieldError(field, "This field is required.");
      return false;
    }
    if (field.type === "number" && value !== "") {
      const n = Number(value);
      if (Number.isNaN(n)) {
        fieldError(field, "Enter a number.");
        return false;
      }
      if (field.min !== "" && n < Number(field.min)) {
        fieldError(field, "Must be " + field.min + " or more.");
        return false;
      }
    }
    if (field.type === "date" && value) {
      const max = field.getAttribute("max");
      if (max && value > max) {
        fieldError(field, "That date is in the future.");
        return false;
      }
    }
    if (field.minLength > 0 && value && value.length < field.minLength) {
      fieldError(field, "Use at least " + field.minLength + " characters.");
      return false;
    }
    if (field.maxLength > 0 && value.length > field.maxLength) {
      fieldError(field, "Use at most " + field.maxLength + " characters.");
      return false;
    }
    if (field.type === "email" && value && !/^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$/.test(value)) {
      fieldError(field, "Enter a valid email address.");
      return false;
    }
    return true;
  }

  function wire(form) {
    const fields = Array.from(
      form.querySelectorAll("input:not([type=hidden]):not([disabled]), select:not([disabled])")
    );

    // validate on blur, clear on input — no nagging while typing
    fields.forEach(function (field) {
      field.addEventListener("blur", function () { validateField(field); });
      field.addEventListener("input", function () {
        if (field.classList.contains("is-invalid")) clearError(field);
      });
      if (field.type === "file") {
        field.addEventListener("change", function () {
          const label = field.parentNode.querySelector("[data-file-name]");
          const file = field.files && field.files[0];
          if (label) label.textContent = file ? file.name : "No file chosen";
          validateField(field);
        });
      }
    });

    form.addEventListener("submit", function (event) {
      let firstBad = null;
      const radioGroupsSeen = new Set();

      fields.forEach(function (field) {
        if (field.type === "radio") {
          if (radioGroupsSeen.has(field.name)) return;
          radioGroupsSeen.add(field.name);
          const group = form.querySelectorAll('input[type=radio][name="' + field.name + '"]');
          const anyChecked = Array.from(group).some(function (r) { return r.checked; });
          if (field.required && !anyChecked) {
            fieldError(group[group.length - 1], "Choose one of these.");
            if (!firstBad) firstBad = group[0];
          }
          return;
        }
        if (!validateField(field) && !firstBad) firstBad = field;
      });

      if (firstBad) {
        event.preventDefault();
        firstBad.scrollIntoView({ block: "center", behavior: "smooth" });
        firstBad.focus({ preventScroll: true });
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll("form[data-validate]").forEach(wire);
  });
})();
