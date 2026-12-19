// Checkout links: the Buy Me a Coffee shop pages. Change them here only.
const BUY = {
  game: "https://buymeacoffee.com/evidenceroomfiles/e/612500",
  book: "https://buymeacoffee.com/evidenceroomfiles/e/612503",
};
document.querySelectorAll("[data-buy]").forEach(a => {
  const url = BUY[a.dataset.buy];
  if (url) a.href = url;
});

document.documentElement.classList.add("js");

// Radio lines light up one after another when they come into view
const lines = [...document.querySelectorAll("#radio li")];
new IntersectionObserver((e, o) => {
  if (!e[0].isIntersecting) return;
  o.disconnect();
  lines.forEach((l, i) => setTimeout(() => l.classList.add("on"), i * 650));
}, { threshold: .25 }).observe(document.getElementById("radio"));

// 911 call with the transcript following along
const audio = document.getElementById("audio"), bar = document.getElementById("bar"),
      label = document.getElementById("playlabel"), clock = document.getElementById("clock"),
      icon = document.getElementById("playicon"), box = document.getElementById("transcript"),
      rows = [...box.querySelectorAll("p")];
const LENGTH = 61;
document.getElementById("play").onclick = () => audio.paused ? audio.play() : audio.pause();
audio.onplay = () => { label.textContent = "Pause"; icon.setAttribute("d", "M6 4h4v16H6zM14 4h4v16h-4z"); };
audio.onpause = () => { label.textContent = audio.ended ? "Play it again" : "Keep listening"; icon.setAttribute("d", "M7 4v16l13-8z"); };
audio.ontimeupdate = () => {
  const t = audio.currentTime, left = Math.max(0, Math.round((audio.duration || LENGTH) - t));
  bar.style.width = 100 * t / (audio.duration || LENGTH) + "%";
  clock.textContent = Math.floor(left / 60) + ":" + String(left % 60).padStart(2, "0");
  const now = rows.filter(r => +r.dataset.t <= t).pop();
  if (now && !now.classList.contains("now")) {
    rows.forEach(r => r.classList.toggle("now", r === now));
    box.scrollTo({ top: now.offsetTop - box.clientHeight / 3, behavior: "smooth" });
  }
};

// Pick a suspect
const verdict = document.getElementById("verdict");
document.querySelectorAll(".sus").forEach(card => {
  card.setAttribute("aria-pressed", "false");
  card.onclick = () => {
    document.querySelectorAll(".sus").forEach(c => c.setAttribute("aria-pressed", c === card));
    document.getElementById("verdict-text").textContent =
      "You picked " + card.dataset.name + ". The District Attorney won't move on a hunch. Show which page of the file proves it.";
    verdict.hidden = false;
  };
});

// Phone: a buy button that stays in reach, but not on top of the order section
const sticky = document.getElementById("sticky");
const near = new Set();
const io = new IntersectionObserver(es => {
  es.forEach(e => e.isIntersecting ? near.add(e.target) : near.delete(e.target));
  sticky.classList.toggle("show", near.size === 0);
});
[".hero", "#order", ".last"].forEach(s => io.observe(document.querySelector(s)));
