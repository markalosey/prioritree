// app.js — the web tier's Web Components: pt-copy + the data-pt-path navigation delegation (web-brief §4 route 1; the design §5 — authored source per R9/R10)
class PtCopy extends HTMLElement {
  connectedCallback() {
    const value = this.getAttribute("value") ?? "";
    const label = this.getAttribute("label") ?? "Copy";
    const button = document.createElement("sl-button");
    button.textContent = label;
    button.addEventListener("click", () => {
      navigator.clipboard.writeText(value);
      button.textContent = "Copied";
      window.setTimeout(() => { button.textContent = label; }, 2000);
    });
    this.replaceChildren(button);
  }
}
customElements.define("pt-copy", PtCopy);
document.addEventListener("submit", (event) => {
  const form = event.target;
  const path = form.getAttribute("data-pt-path");
  if (path === null) { return; }
  event.preventDefault();
  const stem = form.querySelector("input[name='stem']").value.trim();
  if (stem) { window.location.assign(path.replace("{stem}", encodeURIComponent(stem))); }
});

// The register form's live mint preview (cycle-1 §1, FR-UX-0001 — the ids minted
// from labels, never asked): the slug law mirrored client-side, the server the
// authority; each label's help-text teaches the minted id live, the duplicate
// roots previewing their suffixed forms (the first slug free, collisions
// suffixed -2, -3 upward); the empty slug refused at the edge via the docs'
// setCustomValidity form (the pinned form-controls extraction :137-143 — a
// non-empty string blocks the submit, an empty string clears it).
const SLUG_DASHES = /[^a-z0-9]+/g;
const slug = (label) => label.trim().toLowerCase().replace(SLUG_DASHES, "-").replace(/^-+|-+$/g, "");
const MINT_TEACHING = "the id is minted from the label";
const MINT_EDGE_MESSAGE = "this label mints no id — include a letter or a number";
const registerForm = document.querySelector("form[hx-post='/ui/register']");
if (registerForm !== null) {
  const labelInputs = Array.from(registerForm.querySelectorAll("sl-input[name='item-label']"));
  const refreshMintPreviews = () => {
    const minted = new Set();
    for (const labelInput of labelInputs) {
      if (labelInput.value.trim() === "") {
        labelInput.setCustomValidity("");
        labelInput.helpText = MINT_TEACHING;
        continue;
      }
      const root = slug(labelInput.value);
      if (root === "") {
        labelInput.setCustomValidity(MINT_EDGE_MESSAGE);
        labelInput.helpText = MINT_EDGE_MESSAGE;
        continue;
      }
      let candidate = root;
      let suffix = 1;
      while (minted.has(candidate)) {
        suffix += 1;
        candidate = `${root}-${suffix}`;
      }
      minted.add(candidate);
      labelInput.setCustomValidity("");
      labelInput.helpText = `mints the id: ${candidate}`;
    }
  };
  for (const labelInput of labelInputs) {
    labelInput.addEventListener("sl-input", refreshMintPreviews);
  }
}

// The judge card's class toggle (cycle-1 §3a, FR-UX-0005+0006 — the ruled
// product seam): the click flips the hidden comparator-class field
// human<->llm and re-renders the sl-icon's face (person for human, cpu for
// llm — the pinned avatar extraction's icon slot), the avatar's label, and
// the toggle-word to the new class — the existing document-level delegation
// pattern; the vote route remembers the class at the session (web.py's
// 200-arm write, piece 7c's landing), the flip here never posts alone.
document.addEventListener("click", (event) => {
  const toggle = event.target.closest(".class-toggle");
  if (toggle === null) { return; }
  const field = document.getElementById("comparator-class");
  const nextClass = field.value === "human" ? "llm" : "human";
  field.value = nextClass;
  const face = toggle.querySelector("sl-icon");
  face.setAttribute("name", nextClass === "llm" ? "cpu" : "person");
  const ariaLabel = `walking the ${nextClass} pass — click to switch`;
  toggle.setAttribute("aria-label", ariaLabel);
  toggle.querySelector("sl-avatar").setAttribute("label", ariaLabel);
  toggle.querySelector(".toggle-word").textContent = `the ${nextClass} pass — click to switch`;
});

// The sitting's state drawer (cycle-1 §3f, FR-UX-0005+0006 — the drawer the
// honest state lane calls home): the state-open button's click calls the
// drawer's show() — the pinned drawer extraction :783's own form
// (openButton.addEventListener('click', () => drawer.show()), the
// module-scope query + null guard the register form's own discipline); the
// default close behavior stands (the pinned extraction :835 — "the default
// behavior is the best behavior": the close button, the overlay, the
// Escape key; no contained, no modal overrides).
const stateDrawer = document.querySelector(".state-drawer");
const stateOpener = document.querySelector(".state-open");
if (stateDrawer !== null && stateOpener !== null) {
  stateOpener.addEventListener("click", () => stateDrawer.show());
}
