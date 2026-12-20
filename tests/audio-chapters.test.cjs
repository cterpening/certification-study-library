// Run with node --test tests/audio-chapters.test.cjs
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function fixture(fetch) {
  const plays = [], navigation = [], listeners = {};
  const player = {
    src: "https://example.org/guide.mp3", readyState: 1, currentTime: 0,
    addEventListener(name, handler) { listeners[name] = handler; },
    pause() { this.paused = true; },
    async play() { this.paused = false; plays.push(this.currentTime); listeners.play(); },
    load() { listeners.loadedmetadata(); },
  };
  const links = [30, 60].map(time => ({
    href: player.src + "#t=" + time,
    addEventListener(name, handler) { this.click = handler; },
  }));
  const document = {
    querySelectorAll(selector) { return selector.startsWith("audio") ? [player] : links; },
  };
  const script = path.join(__dirname, "../website/assets/javascripts/audio-chapters.js");
  vm.runInNewContext(fs.readFileSync(script, "utf8"), {
    URL, document, fetch, window: { location: { assign: url => navigation.push(url) } },
  });
  return { plays, navigation, player, click: n => links[n].click({button: 0, preventDefault() {}}) };
}

test("a slow range probe plays only the latest requested chapter", async () => {
  const { click, plays } = fixture(async () => ({status: 206}));
  const requests = [click(0), click(1)];
  assert.deepEqual(plays, []);
  await Promise.all(requests);
  assert.deepEqual(plays, [60]);
});

test("a failed probe preserves the chapter fragment and allows retry", async () => {
  let failed = false;
  const { click, plays, navigation } = fixture(async () => {
    if (!failed) { failed = true; throw new Error("offline"); }
    return {status: 206};
  });
  await click(0);
  assert.deepEqual(plays, []);
  assert.deepEqual(navigation, ["https://example.org/guide.mp3#t=30"]);
  await click(1);
  assert.deepEqual(plays, [60]);
});

test("manual playback and pause cancel a pending chapter", async () => {
  const { click, player, plays } = fixture(async () => ({status: 206}));
  const pending = click(1);
  await player.play();
  player.pause();
  await pending;
  assert.deepEqual(plays, [0]);
});

test("a whole-file response is reused and playback waits for metadata", async () => {
  let requests = 0;
  const { click, plays, player } = fixture(async () => {
    requests++;
    return {status: 200, ok: true, blob: async () => new Blob(["audio"])};
  });
  await click(1);
  await click(0);
  assert.equal(requests, 1);
  assert.deepEqual(plays, [60, 30]);
  URL.revokeObjectURL(player.src);
});
