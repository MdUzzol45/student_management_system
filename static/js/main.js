document.addEventListener("DOMContentLoaded", () => {
  const el = document.getElementById("datetime");
  if (!el) return;

  const updateTime = () => {
    el.textContent = new Date().toLocaleString();
  };

  updateTime();
  setInterval(updateTime, 1000);
});