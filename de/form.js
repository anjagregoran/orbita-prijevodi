// Quote forms: send the enquiry and the attached documents straight to both offices (send.php)
document.querySelectorAll(".send-form").forEach((form) => {
  const note = form.querySelector(".form-note");
  const button = form.querySelector('button[type="submit"]');
  const MAX_FILES = 10, MAX_BYTES = 20 * 1024 * 1024;
  const say = (text, ok) => { note.textContent = text; note.classList.toggle("ok", !!ok); };
  // How long the visitor spent on the form: robots send it within a second or two, people never do
  let openedAt = Date.now();
  const spent = document.createElement("input");
  spent.type = "hidden"; spent.name = "t";
  form.appendChild(spent);

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = form.elements.name.value.trim();
    const email = form.elements.email.value.trim();
    const phone = form.elements.phone.value.trim();
    if (!name) { say("Bitte geben Sie Ihren Vor- und Nachnamen ein, damit wir wissen, wem wir antworten."); form.elements.name.focus(); return; }
    if (!email && !phone) { say("Bitte geben Sie Ihre E-Mail-Adresse oder Telefonnummer ein, damit wir Ihnen ein Angebot senden können."); form.elements.email.focus(); return; }
    if (email && !form.elements.email.checkValidity()) { say("Bitte überprüfen Sie Ihre E-Mail-Adresse."); form.elements.email.focus(); return; }
    const files = [...form.querySelector('input[type="file"]').files];
    if (files.length > MAX_FILES) { say(`Sie können höchstens ${MAX_FILES} Dateien anhängen.`); return; }
    if (files.reduce((n, f) => n + f.size, 0) > MAX_BYTES) { say("Die Dateien sind zusammen größer als 20 MB. Bitte senden Sie sie in zwei Anfragen oder per E-Mail."); return; }

    spent.value = String(Date.now() - openedAt);
    button.disabled = true;
    say("Anfrage wird gesendet …");
    try {
      const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
      const data = await res.json();
      if (!res.ok || !data.ok) throw new Error(data.error || "send");
      form.reset();
      openedAt = Date.now();
      const within = form.dataset.quote || "einer halben Stunde";
      say(`Vielen Dank! Ihre Anfrage wurde gesendet. Unser Angebot erhalten Sie spätestens nach ${within}.`, true);
      if (window.orbitaTrack) window.orbitaTrack("generate_lead", { form: form.id || "landing" });
    } catch (err) {
      say(err.message && err.message !== "send" && !/JSON/.test(err.message) ? err.message
        : "Ihre Anfrage konnte gerade nicht gesendet werden. Bitte senden Sie uns Ihr Dokument per E-Mail an info@orbitaprijevodi.com oder per WhatsApp an 098 163 19 30.");
    } finally {
      button.disabled = false;
    }
  });

  // The questions follow the chosen service: date, place and duration for interpreting, an editable file for proofreading
  const interp = form.querySelector(".ask-interp"), lekt = form.querySelector(".ask-lektura");
  const fit = () => {
    const chosen = [...form.querySelectorAll('[name="svc[]"]:checked')].map((c) => c.value);
    const fixed = form.elements.service && form.elements.service.value;
    if (fixed) chosen.push(fixed);
    if (interp) interp.hidden = !chosen.includes("Mündliche Übersetzungen");
    if (lekt) lekt.hidden = !chosen.includes("Lektorat und Korrektorat");
  };
  form.addEventListener("change", fit);
  form.addEventListener("svc", fit);
  form.addEventListener("reset", () => setTimeout(fit));
  setTimeout(fit);

  // Show which files are attached
  const input = form.querySelector('input[type="file"]'), hint = form.querySelector(".file-hint");
  const base = hint.textContent;
  input.addEventListener("change", () => {
    const n = input.files.length;
    hint.textContent = n ? [...input.files].map((f) => f.name).join(", ") : base;
  });
});
