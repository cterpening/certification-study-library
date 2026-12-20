// Keep ordinary MP3 links for readers outside the library player.
let currentRequest;
// A manual control action takes precedence over a pending chapter download.
for (const player of document.querySelectorAll("audio")) {
  player.addEventListener("play", () => { currentRequest = undefined; });
}
for (const player of document.querySelectorAll("audio[src]")) {
  const source = player.src;
  let playableSource;

  async function resolveSource() {
    if (!/^https?:/.test(source)) return source;
    // A server that ignores Range returns the whole MP3. Reuse that response for seeking.
    const response = await fetch(source, { headers: { Range: "bytes=0-0" }, cache: "no-store" });
    if (response.status === 206) return source;
    if (!response.ok) throw new Error("Audio download failed");
    return URL.createObjectURL(await response.blob());
  }

  for (const link of document.querySelectorAll('a[href*=".mp3#t="]')) {
    const target = new URL(link.href);
    const chapter = /^#t=(\d+)$/.exec(target.hash);
    target.hash = "";
    if (!chapter || target.href !== source) continue;

    link.addEventListener("click", async (event) => {
      if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const request = {};
      currentRequest = request;
      document.querySelectorAll("audio").forEach((other) => other.pause());
      try {
        playableSource ??= resolveSource();
        const url = await playableSource;
        if (currentRequest !== request || !player.paused) return;
        const seek = () => {
          if (currentRequest !== request) return;
          player.currentTime = Number(chapter[1]);
          player.play().catch(() => player.focus());
        };
        if (player.src !== url || player.readyState === 0) {
          player.addEventListener("loadedmetadata", seek, { once: true });
          if (player.src !== url) player.src = url;
          player.load();
        } else {
          seek();
        }
      } catch {
        playableSource = undefined;
        if (currentRequest === request) window.location.assign(link.href);
      }
    });
  }
}
