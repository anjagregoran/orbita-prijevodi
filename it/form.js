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
    if (!name) { say("Inserite nome e cognome, così sapremo a chi rispondere."); form.elements.name.focus(); return; }
    if (!email && !phone) { say("Inserite un indirizzo e-mail o un numero di telefono, così potremo inviarVi il preventivo."); form.elements.email.focus(); return; }
    if (email && !form.elements.email.checkValidity()) { say("Controllate l’indirizzo e-mail."); form.elements.email.focus(); return; }
    const files = [...form.querySelector('input[type="file"]').files];
    if (files.length > MAX_FILES) { say(`Potete allegare al massimo ${MAX_FILES} file.`); return; }
    if (files.reduce((n, f) => n + f.size, 0) > MAX_BYTES) { say("I file superano complessivamente i 20 MB. Inviateli con due richieste separate o via e-mail."); return; }

    spent.value = String(Date.now() - openedAt);
    button.disabled = true;
    say("Invio della richiesta in corso…");
    try {
      const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
      const data = await res.json();
      if (!res.ok || !data.ok) throw new Error(data.error || "send");
      form.reset();
      openedAt = Date.now();
      const within = form.dataset.quote || "mezz’ora";
      say(`Grazie! La richiesta è stata inviata e Vi manderemo il preventivo entro ${within} al massimo.`, true);
      if (window.orbitaTrack) window.orbitaTrack("generate_lead", { form: form.id || "landing" });
    } catch (err) {
      say(err.message && err.message !== "send" && !/JSON/.test(err.message) ? err.message
        : "Al momento non è stato possibile inviare la richiesta. Inviateci il documento all’indirizzo info@orbitaprijevodi.com o tramite WhatsApp al numero 098 163 19 30.");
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
    if (interp) interp.hidden = !chosen.includes("Interpretariato");
    if (lekt) lekt.hidden = !chosen.includes("Revisione e correzione di bozze");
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
