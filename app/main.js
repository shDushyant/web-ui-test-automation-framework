const filterButtons = document.querySelectorAll(".segmented [data-browser]");
const rows = document.querySelectorAll(".test-row");
const runButton = document.querySelector("[data-testid='run-suite-button']");
const refreshButton = document.querySelector("[data-testid='refresh-button']");
const settingsForm = document.querySelector("[data-testid='settings-form']");
const toast = document.querySelector("[data-testid='settings-toast']");

function setFilter(browser) {
  filterButtons.forEach((button) => {
    button.classList.toggle("active", button.dataset.browser === browser);
  });

  rows.forEach((row) => {
    row.hidden = browser !== "all" && row.dataset.browser !== browser;
  });
}

function updateRunState(label, disabled) {
  runButton.disabled = disabled;
  runButton.lastChild.textContent = ` ${label}`;
}

document.querySelectorAll(".segmented button").forEach((button) => {
  button.addEventListener("click", () => setFilter(button.dataset.browser));
});

runButton.addEventListener("click", () => {
  updateRunState("Running", true);
  window.setTimeout(() => {
    updateRunState("Run suite", false);
    toast.textContent = "Suite completed. Report is ready.";
  }, 500);
});

refreshButton.addEventListener("click", () => {
  toast.textContent = "Metrics refreshed.";
});

settingsForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const form = new FormData(settingsForm);
  const browser = form.get("browser");
  toast.textContent = `Saved ${browser} run configuration.`;
});
