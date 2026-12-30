// The video loads from YouTube (privacy-enhanced mode) only when the visitor presses play: the page stays fast and sets no cookies before that.
document.querySelectorAll(".player").forEach(p => {
  p.querySelector(".poster").onclick = () => {
    const f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + p.dataset.vid + "?autoplay=1&rel=0";
    f.title = "YouTube video";
    f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    f.allowFullscreen = true;
    p.replaceChildren(f);
  };
});
