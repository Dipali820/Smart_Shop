// Wait until the page content is loaded
document.addEventListener("DOMContentLoaded", function () {
  // Get DOM elements
  var modal = document.getElementById("myModal");
  var openBtn = document.getElementById("openBtn");
  var closeBtn = document.querySelector(".close");

  // Open modal when button is clicked
  openBtn.addEventListener("click", function () {
    modal.style.display = "block";
  });

  // Close modal when 'X' is clicked
  closeBtn.addEventListener("click", function () {
    modal.style.display = "none";
  });

  // Close modal when clicking outside the modal content
  window.addEventListener("click", function (event) {
    if (event.target === modal) {
      modal.style.display = "none";
    }
  });
});
