(() => {
  const { t } = window.i18n;
  const roundDuration = 15;
  const playfield = document.querySelector("#playfield");
  const target = document.querySelector("#target");
  const fieldMessage = document.querySelector("#field-message");
  const timeDisplay = document.querySelector("#time");
  const hitsDisplay = document.querySelector("#hits");
  const rateDisplay = document.querySelector("#rate");
  const result = document.querySelector("#result");
  const rating = document.querySelector("#rating");
  const startButton = document.querySelector("#start");
  const againButton = document.querySelector("#again");
  let hits = 0;
  let startedAt = 0;
  let endAt = 0;
  let timerId = null;
  let previousPosition = null;

  function moveTarget() {
    const padding = 28;
    const width = playfield.clientWidth;
    const height = playfield.clientHeight;
    let position;

    do {
      position = {
        x: padding + Math.random() * Math.max(0, width - padding * 2),
        y: padding + Math.random() * Math.max(0, height - padding * 2)
      };
    } while (
      previousPosition &&
      Math.hypot(position.x - previousPosition.x, position.y - previousPosition.y) < Math.min(width, height) * 0.25
    );

    previousPosition = position;
    target.style.left = `${(position.x / width) * 100}%`;
    target.style.top = `${(position.y / height) * 100}%`;
  }

  function finishRound() {
    clearInterval(timerId);
    timerId = null;
    target.hidden = true;
    fieldMessage.hidden = false;
    startButton.hidden = true;
    againButton.hidden = false;
    timeDisplay.textContent = `0 ${t("seconds")}`;

    const elapsedSeconds = Math.max((endAt - startedAt) / 1000, 0.001);
    const clicksPerMinute = Math.round((hits / elapsedSeconds) * 60);
    rateDisplay.textContent = `${clicksPerMinute} RPM`;
    result.textContent = t("rpmResult", hits, clicksPerMinute);
    rating.textContent = t("rpmRate", clicksPerMinute);
    againButton.focus();
  }

  function updateTimer() {
    const remaining = Math.max(0, endAt - performance.now());
    timeDisplay.textContent = `${(remaining / 1000).toFixed(1)} ${t("seconds")}`;
    if (remaining === 0) finishRound();
  }

  function startRound() {
    clearInterval(timerId);
    hits = 0;
    previousPosition = null;
    hitsDisplay.textContent = "0";
    rateDisplay.textContent = "— RPM";
    result.textContent = "";
    rating.textContent = "";
    startButton.hidden = true;
    againButton.hidden = true;
    fieldMessage.hidden = true;
    target.hidden = false;
    startedAt = performance.now();
    endAt = startedAt + roundDuration * 1000;
    moveTarget();
    target.focus();
    updateTimer();
    timerId = setInterval(updateTimer, 50);
  }

  target.addEventListener("click", () => {
    if (timerId === null) return;
    hits += 1;
    hitsDisplay.textContent = String(hits);
    moveTarget();
  });

  startButton.addEventListener("click", startRound);
  againButton.addEventListener("click", startRound);
})();
