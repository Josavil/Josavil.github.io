(() => {
  const { root } = window.i18n;
  const containers = document.querySelectorAll("[data-shots]");
  if (containers.length === 0) return;

  async function load(container) {
    try {
      const response = await fetch(root + container.dataset.shots);
      if (!response.ok) return;
      const shots = await response.json();
      if (!Array.isArray(shots)) return;
      const valid = shots.filter((shot) => typeof shot.src === "string" && typeof shot.alt === "string");
      if (valid.length === 0) return;

      const fragment = document.createDocumentFragment();
      valid.forEach((shot) => {
        const link = document.createElement("a");
        link.href = root + shot.src;
        link.target = "_blank";
        link.rel = "noopener";
        const image = document.createElement("img");
        image.src = root + shot.src;
        image.alt = shot.alt;
        image.loading = "lazy";
        image.decoding = "async";
        link.append(image);
        fragment.append(link);
      });
      container.replaceChildren(fragment);
      container.hidden = false;
    } catch (error) {
      console.error("No se pudieron cargar las capturas.", error);
    }
  }

  containers.forEach((container) => void load(container));
})();
