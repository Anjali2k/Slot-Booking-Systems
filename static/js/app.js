document.addEventListener("DOMContentLoaded", () => {
  const forms = document.querySelectorAll(".book-form");

  forms.forEach(form => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const formData = new FormData(form);

      fetch(form.action, {
        method: "POST",
        body: formData
      })
      .then(response => {
        if (response.redirected) {
          window.location.href = response.url; // redirect to booked slots
        }
      })
      .catch(err => console.error("Booking failed:", err));
    });
  });
});