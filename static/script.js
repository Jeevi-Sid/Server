function sayHello() {
  alert("👋 Hello from JavaScript served by Python!");
}

function toggleTheme() {
  const root = document.documentElement;
  const isDark = document.body.classList.toggle("dark-theme");

  if (isDark) {
    root.style.setProperty("--bg-color", "#121212");           // page background
    root.style.setProperty("--text-color", "#f0f0f0");          // body text
    root.style.setProperty("--container-bg", "#1f1f1f");        // white box
    root.style.setProperty("--button-bg", "#444");              // button background
    root.style.setProperty("--button-text", "#fff");            // button text
  } else {
    root.style.setProperty("--bg-color", "#f0f0f0");
    root.style.setProperty("--text-color", "#222");
    root.style.setProperty("--container-bg", "#ffffff");
    root.style.setProperty("--button-bg", "#4CAF50");
    root.style.setProperty("--button-text", "#ffffff");
  }
}

