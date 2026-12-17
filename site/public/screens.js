(() => {
  const css = $("screens").dataset.css;
  const editor = $("source"), preview = $("result"), strip = $("strip");
  const countdown = `<script>
  const clock = document.querySelector(".eva-segments");
  const bar = document.querySelector(".eva-meter");
  const start = performance.now();
  function tick(now) {
    const left = 250 - Math.floor((now - start) / 10) % 251;
    const digits = String(left).padStart(4, "0");
    clock.textContent = "00:" + digits.slice(0, 2) + ":" + digits.slice(2);
    bar.style.setProperty("--eva-level", (left / 250 * 100) + "%");
    requestAnimationFrame(tick);
  }
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    requestAnimationFrame(tick);
  }
</script>`;

  function line(classes, x, y, size, width, text) {
    return `  <text class="eva-${classes}" x="${x}" y="${y}"
    font-size="${size}" textLength="${width}" lengthAdjust="spacingAndGlyphs">${text}</text>`;
  }
  const logo = [
    line("genesis eva-tv", 52, 452, 440, 670, "EVA"),
    line("opening eva-red eva-tv", 54, 777, 435, 974, "TYPE")
  ];
  const scenes = [
    ["EVA Type", "ivory", [
      ...logo,
      line("episode", 636, 870, 80, 381, "EPISODE:01")
    ]],
    ["Midnight Local", "ivory", [
      line("episode", 60, 178, 114, 535, "EPISODE:01"),
      line("eyecatch eva-tv", 50, 550, 375, 980, "MIDNIGHT"),
      line("eyecatch eva-tv", 326, 835, 375, 704, "LOCAL")
    ]],
    ["Departure", "amber", `<div style="container-type:inline-size; aspect-ratio:1; overflow:hidden">
  <div class="eva-led" style="margin:23% 5.6% 0; font-size:33.6cqw; line-height:1; letter-spacing:normal">
    <div class="eva-relay" style="display:flex; justify-content:space-between; font-size:5.1cqw; margin-bottom:1.5cqw">
      <span>DEPARTURE</span><span>T -</span>
    </div>
    <div class="eva-segments" style="transform:scaleX(.89); transform-origin:left">00:02:50</div>
    <div class="eva-meter"></div>
  </div>
</div>`, countdown],
    ["Next stop", "violet", [
      line("episode", 610, 148, 86, 410, "EPISODE:02"),
      line("finale eva-soft-20", 60, 437, 210, 735, "Next stop,"),
      line("finale eva-soft-20", 60, 716, 306, 965, "the Moon.")
    ]],
    ["Passengers", "silver", [
      line("monolith eva-fringe-20", 182, 661, 750, 716, "00"),
      line("monolith eva-fringe-60", 60, 833, 182, 960, "PASSENGERS")
    ]],
    ["The bell", "ivory", [
      line("episode", 63, 144, 92, 445, "EPISODE:03"),
      line("rebuild eva-tv", 60, 442, 307, 966, "Then who"),
      line("rebuild eva-tv", 60, 624, 225, 665, "rang the"),
      line("rebuild eva-red eva-tv", 570, 915, 325, 454, "bell?")
    ]],
    ["End credits", "ivory", [
      ...logo,
      line("finale", 62, 874, 90, 439, "Nine free fonts"),
      line("relay", 560, 864, 65, 456, "evatype.dev")
    ]]
  ].map(([name, print, lines, script = ""]) => {
    const art = typeof lines === "string" ? lines : `<svg viewBox="0 0 1080 1080" fill="currentColor"
  style="display:block; --eva-soft:.16; --eva-fringe:.3">
${lines.join("\n")}
</svg>`;
    const original = `<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<link rel="stylesheet" href="${css}">

<body class="eva-screen eva-${print} eva-grain eva-live" style="margin:0">
${art}
${script}</body>`;
    return { name, print, art, original, draft: original };
  });

  let active;
  function run() {
    active.draft = editor.value;
    // The sandbox needs an absolute URL, even when testing unpublished CSS.
    const stylesheet = new URL(new URL(css).pathname, location.origin);
    preview.srcdoc = editor.value.replace(css, stylesheet.href);
  }
  function select(scene, button) {
    if (active) active.draft = editor.value;
    active = scene;
    for (const item of strip.children) item.setAttribute("aria-pressed", item === button);
    $("scene-name").textContent = scene.name;
    preview.title = scene.name + " preview";
    editor.value = scene.draft;
    editor.scrollTop = 0;
    run();
  }
  for (const scene of scenes) {
    const button = document.createElement("button");
    button.title = scene.name;
    button.setAttribute("aria-label", scene.name);
    button.innerHTML = `<div class="eva-screen eva-${scene.print}">${scene.art}</div>`;
    button.onclick = () => select(scene, button);
    strip.append(button);
  }
  $("run").onclick = run;
  editor.onkeydown = e => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      run();
    }
  };
  $("restore").onclick = () => {
    editor.value = active.original;
    run();
  };
  const copy = $("copy-source");
  copy.onclick = async () => {
    try {
      await navigator.clipboard.writeText(editor.value);
      copy.textContent = "Copied";
    } catch {
      editor.select();
      copy.textContent = "Selected";
    }
    setTimeout(() => { copy.textContent = "Copy"; }, 1400);
  };
  select(scenes[0], strip.firstElementChild);
})();
