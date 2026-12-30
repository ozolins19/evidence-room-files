// Email sign-up ("Get the next case by email"). The boxes stay hidden until FORM_URL is set.
// FORM_URL = the MailerLite form's subscribe address: https://assets.mailerlite.com/jsonp/<account id>/forms/<form id>/subscribe
const FORM_URL = ""; // off until a non-home postal address is set in MailerLite; was https://assets.mailerlite.com/jsonp/2894582/forms/208275815229556453/subscribe
if (FORM_URL) {
  document.querySelectorAll(".signup").forEach(box => {
    box.hidden = false;
    const form = box.querySelector("form"), state = box.querySelector(".state"), send = form.querySelector("button");
    form.onsubmit = async e => {
      e.preventDefault();
      send.disabled = true;
      state.className = "state";
      state.textContent = "Signing you up...";
      try {
        const body = new FormData();
        body.append("fields[email]", form.email.value);
        body.append("ml-submit", "1");
        body.append("anticsrf", "true");
        const r = await fetch(FORM_URL, { method: "POST", body });
        if (!(await r.json()).success) throw 0;
        form.reset();
        state.textContent = "Almost done: check your inbox and press the button in our email to confirm.";
      } catch {
        state.className = "state bad";
        state.textContent = "That didn't go through. Please check the address and try again.";
      }
      send.disabled = false;
    };
  });
}
