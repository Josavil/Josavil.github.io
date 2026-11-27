// Tiny i18n helper. The page language comes from <html lang>; <html data-root="../">
// tells scripts where the site root is when a page lives in a subfolder (e.g. /en/).
(() => {
  const lang = document.documentElement.lang === "en" ? "en" : "es";
  const root = document.documentElement.dataset.root || "";
  const strings = {
    es: {
      loadingPhotos: "Cargando fotos…",
      galleryEmptyTitle: "La galería está preparando su primera foto",
      galleryEmptyText: "Añade imágenes a images/gallery/originals/ y genera el índice.",
      backHome: "Volver a Inicio",
      retry: "Intentar de nuevo",
      openPhoto: (title) => `Abrir foto: ${title}`,
      viewGallery: (title) => `Ver galería: ${title}`,
      previewEmpty: "Añade fotos a images/gallery/originals/ para verlas aquí.",
      loadErrorTitle: "No se pudieron cargar las fotos",
      loadErrorText: "Comprueba que se haya generado images/gallery/manifest.json y vuelve a intentarlo.",
      loadErrorShort: "No se pudieron cargar las fotos.",
      galleryLabel: "Galería de fotos",
      themeSummary: "Diseña la página",
      themeTitle: "Taller de estilos",
      themeIntro: "Elige una paleta o crea la tuya. Tu selección se guarda en este navegador. Comprueba que el texto siga siendo legible con tus colores.",
      themePalette: "Paleta",
      themeClassic: "Clásica (original)",
      themeOcean: "Océano",
      themeForest: "Bosque",
      themeSunset: "Atardecer",
      themeNight: "Noche",
      themeCustom: "Personalizada",
      colorBackground: "Fondo de página",
      colorSurface: "Paneles",
      colorText: "Texto",
      colorPrimary: "Color principal",
      colorDeep: "Color principal oscuro",
      colorHighlight: "Acento",
      colorBorder: "Bordes",
      themeReset: "Restaurar estilo original",
      themeSaved: "Estilo guardado en este navegador.",
      themeNoStorage: "El estilo se aplica, pero el navegador no permite guardarlo.",
      themeLoadError: "No se pudieron cargar las preferencias de estilo.",
      themeResetDone: "Estilo original restaurado.",
      themeResetDonePage: "Estilo original restaurado en esta página.",
      themeSessionOnly: "Las preferencias solo durarán mientras esta página esté abierta.",
      cell: (r, c, state) => `Fila ${r}, columna ${c}${state === "given" ? ", pista" : state === "hint" ? ", pista revelada" : ""}`,
      sudokuNew: "Nueva partida lista. ¡Suerte!",
      sudokuWrong: "Hay alguna respuesta incorrecta. ¡Sigue intentándolo!",
      sudokuEmpty: "Vas bien, pero todavía quedan casillas vacías.",
      sudokuSolved: "¡Sudoku resuelto! ¡Muy bien!",
      sudokuCleared: "Tablero listo para empezar de nuevo.",
      sudokuNoBlanks: "No quedan casillas vacías para dar una pista.",
      sudokuHint: "Pista: he rellenado una casilla por ti.",
      rpmRate: (n) => n < 20 ? "Calentando motores: ¡todo gran récord empieza con un clic!"
        : n < 40 ? "Buen ritmo: ¡ya tienes el clic en la punta de los dedos!"
        : n < 60 ? "Reflejos rápidos: ¡ese punto no tuvo escapatoria!"
        : "¡Velocidad de rayo! Tu ratón va a pedirte un descanso.",
      rpmResult: (hits, rpm) => `¡Has acertado ${hits} ${hits === 1 ? "punto" : "puntos"}! Tu ritmo fue de ${rpm} clics por minuto (RPM).`,
      seconds: "s"
    },
    en: {
      loadingPhotos: "Loading photos…",
      galleryEmptyTitle: "The gallery is getting ready for its first photo",
      galleryEmptyText: "Add images to images/gallery/originals/ and build the index.",
      backHome: "Back to Home",
      retry: "Try again",
      openPhoto: (title) => `Open photo: ${title}`,
      viewGallery: (title) => `View gallery: ${title}`,
      previewEmpty: "Add photos to images/gallery/originals/ to see them here.",
      loadErrorTitle: "The photos could not be loaded",
      loadErrorText: "Check that images/gallery/manifest.json has been generated and try again.",
      loadErrorShort: "The photos could not be loaded.",
      galleryLabel: "Photo gallery",
      themeSummary: "Design the page",
      themeTitle: "Style workshop",
      themeIntro: "Pick a palette or create your own. Your choice is saved in this browser. Check that the text stays readable with your colours.",
      themePalette: "Palette",
      themeClassic: "Classic (original)",
      themeOcean: "Ocean",
      themeForest: "Forest",
      themeSunset: "Sunset",
      themeNight: "Night",
      themeCustom: "Custom",
      colorBackground: "Page background",
      colorSurface: "Panels",
      colorText: "Text",
      colorPrimary: "Main colour",
      colorDeep: "Dark main colour",
      colorHighlight: "Accent",
      colorBorder: "Borders",
      themeReset: "Restore original style",
      themeSaved: "Style saved in this browser.",
      themeNoStorage: "The style is applied, but the browser doesn't allow saving it.",
      themeLoadError: "Style preferences could not be loaded.",
      themeResetDone: "Original style restored.",
      themeResetDonePage: "Original style restored on this page.",
      themeSessionOnly: "Preferences will only last while this page is open.",
      cell: (r, c, state) => `Row ${r}, column ${c}${state === "given" ? ", given" : state === "hint" ? ", revealed hint" : ""}`,
      sudokuNew: "New game ready. Good luck!",
      sudokuWrong: "Some answers are wrong. Keep trying!",
      sudokuEmpty: "You're doing well, but some cells are still empty.",
      sudokuSolved: "Sudoku solved! Well done!",
      sudokuCleared: "Board ready to start over.",
      sudokuNoBlanks: "There are no empty cells left to hint.",
      sudokuHint: "Hint: I've filled in a cell for you.",
      rpmRate: (n) => n < 20 ? "Warming up: every great record starts with one click!"
        : n < 40 ? "Good pace: the click is at your fingertips!"
        : n < 60 ? "Fast reflexes: that dot had no escape!"
        : "Lightning speed! Your mouse is going to ask for a break.",
      rpmResult: (hits, rpm) => `You hit ${hits} ${hits === 1 ? "dot" : "dots"}! Your pace was ${rpm} clicks per minute (RPM).`,
      seconds: "s"
    }
  };
  const t = (key, ...args) => {
    const value = strings[lang][key] ?? strings.es[key] ?? key;
    return typeof value === "function" ? value(...args) : value;
  };
  window.i18n = { lang, root, t };
})();
