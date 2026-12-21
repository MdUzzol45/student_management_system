setInterval(() => {
  document.getElementById("datetime").innerHTML =
    new Date().toLocaleString();
}, 1000);