// Safe storage helper
function safeGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
function safeSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

document.addEventListener("DOMContentLoaded", () => {
  // Footer year + URL
  document.getElementById("year").textContent = new Date().getFullYear();
  document.getElementById("urlText").textContent = window.location.href;

  // Dark / light theme
  const themeBtn = document.getElementById("themeToggle");
  if (safeGet("cv-theme") === "dark") document.body.classList.add("dark");
  themeBtn.addEventListener("click", () => {
    document.body.classList.toggle("dark");
    safeSet("cv-theme", document.body.classList.contains("dark") ? "dark" : "light");
  });

  // About: see more / less
  const about = document.getElementById("aboutText");
  const aboutBtn = document.getElementById("aboutToggle");
  aboutBtn.addEventListener("click", () => {
    const open = about.classList.toggle("clamp") === false;
    aboutBtn.textContent = open ? "see less" : "…see more";
  });

  // Contact box toggle
  document.getElementById("contactBtn").addEventListener("click", () => {
    document.getElementById("contactBox").classList.toggle("hidden");
  });

  // Copy profile link
  const copyBtn = document.getElementById("copyBtn");
  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(window.location.href);
      copyBtn.textContent = "Copied ✓";
    } catch (e) {
      copyBtn.textContent = "Copy failed";
    }
    setTimeout(() => (copyBtn.textContent = "Copy profile link"), 1500);
  });

  // Skill filter chips
  const chips = document.querySelectorAll("#skillFilters .chip");
  const skills = document.querySelectorAll(".skill");
  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      chips.forEach((c) => c.classList.remove("active"));
      chip.classList.add("active");
      const cat = chip.dataset.cat;
      skills.forEach((s) => {
        s.style.display = cat === "all" || s.dataset.cat === cat ? "" : "none";
      });
    });
  });

  // Search: dim items that don't match
  document.getElementById("search").addEventListener("input", (e) => {
    const q = e.target.value.trim().toLowerCase();
    document.querySelectorAll(".searchable").forEach((el) => {
      const hit = !q || el.textContent.toLowerCase().includes(q);
      el.classList.toggle("dim", !hit);
    });
  });

  // Active nav link on scroll
  const links = document.querySelectorAll(".nav-link");
  const sections = [...links].map((l) => document.querySelector(l.getAttribute("href")));
  const navObserver = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (en.isIntersecting) {
        links.forEach((l) => l.classList.toggle("active", l.getAttribute("href") === "#" + en.target.id));
      }
    });
  }, { rootMargin: "-40% 0px -55% 0px" });
  sections.forEach((s) => s && navObserver.observe(s));

  // Fade-in on scroll
  const cards = document.querySelectorAll(".main-col .card");
  cards.forEach((c) => c.classList.add("reveal"));
  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) en.target.classList.add("show"); });
  }, { threshold: 0.08 });
  cards.forEach((c) => revealObserver.observe(c));
});
