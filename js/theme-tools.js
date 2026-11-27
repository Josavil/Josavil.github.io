(() => {
  const { t } = window.i18n;
  const themeTools = document.createElement("details");
  themeTools.className = "theme-tools";
  themeTools.innerHTML = `
    <summary>${t("themeSummary")}</summary>
    <div class="theme-panel" id="theme-panel">
      <h2>${t("themeTitle")}</h2>
      <p>${t("themeIntro")}</p>
      <label for="theme-preset">${t("themePalette")}</label>
      <select id="theme-preset">
        <option value="classic">${t("themeClassic")}</option>
        <option value="ocean">${t("themeOcean")}</option>
        <option value="forest">${t("themeForest")}</option>
        <option value="sunset">${t("themeSunset")}</option>
        <option value="night">${t("themeNight")}</option>
        <option value="custom">${t("themeCustom")}</option>
      </select>
      <div class="theme-color-controls" id="theme-colors" hidden>
        <label for="color-background">${t("colorBackground")}<input id="color-background" type="color" data-color="page-bg"></label>
        <label for="color-surface">${t("colorSurface")}<input id="color-surface" type="color" data-color="paper"></label>
        <label for="color-text">${t("colorText")}<input id="color-text" type="color" data-color="ink"></label>
        <label for="color-primary">${t("colorPrimary")}<input id="color-primary" type="color" data-color="blue"></label>
        <label for="color-deep">${t("colorDeep")}<input id="color-deep" type="color" data-color="blue-dark"></label>
        <label for="color-highlight">${t("colorHighlight")}<input id="color-highlight" type="color" data-color="orange"></label>
        <label for="color-border">${t("colorBorder")}<input id="color-border" type="color" data-color="line"></label>
      </div>
      <button class="button secondary" id="theme-reset" type="button">${t("themeReset")}</button>
      <p id="theme-status" role="status" aria-live="polite"></p>
    </div>
  `;
  document.body.append(themeTools);
})();
