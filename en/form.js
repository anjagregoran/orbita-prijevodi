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
    if (!name) { say("Please enter your full name so that we know who we are replying to."); form.elements.name.focus(); return; }
    if (!email && !phone) { say("Please enter your e-mail address or phone number so that we can send you a quote."); form.elements.email.focus(); return; }
    if (email && !form.elements.email.checkValidity()) { say("Please check your e-mail address."); form.elements.email.focus(); return; }
    const files = [...form.querySelector('input[type="file"]').files];
    if (files.length > MAX_FILES) { say(`You can attach up to ${MAX_FILES} files.`); return; }
    if (files.reduce((n, f) => n + f.size, 0) > MAX_BYTES) { say("Your files are larger than 20 MB in total. Please send them in two enquiries or by e-mail."); return; }

    spent.value = String(Date.now() - openedAt);
    button.disabled = true;
    say("Sending your enquiry…");
    try {
      const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
      const data = await res.json();
      if (!res.ok || !data.ok) throw new Error(data.error || "send");
      form.reset();
      openedAt = Date.now();
      const within = form.dataset.quote || "half an hour";
      say(`Thank you! Your enquiry has been sent, and we will send you a quote within ${within} at the latest.`, true);
      if (window.orbitaTrack) window.orbitaTrack("generate_lead", { form: form.id || "landing" });
    } catch (err) {
      say(err.message && err.message !== "send" && !/JSON/.test(err.message) ? err.message
        : "Your enquiry could not be sent just now. Please send us the document at info@orbitaprijevodi.com or via WhatsApp on 098 163 19 30.");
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
    if (interp) interp.hidden = !chosen.includes("Interpreting");
    if (lekt) lekt.hidden = !chosen.includes("Language editing and proofreading");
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
