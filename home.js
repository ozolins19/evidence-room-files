// Contact form. The public Web3Forms access key stands in for our inbox: never write the address itself here.
// No key = the whole contact section stays hidden.
const FORM_KEY = "4c6d02a9-c3f3-4517-a4c1-6a11a877a985";
if (FORM_KEY) {
  document.querySelectorAll("#contact, [data-contact]").forEach(e => e.hidden = false);
  const form = document.getElementById("form"), state = document.getElementById("state"), send = form.querySelector("button");
  form.onsubmit = async e => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    send.disabled = true;
    state.className = "state";
    state.textContent = "Sending...";
    try {
      const r = await fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({ ...data, access_key: FORM_KEY, from_name: "Evidence Room Files website", subject: "Website: " + data.topic }),
      });
      if (!(await r.json()).success) throw 0;
      form.reset();
      state.textContent = "Thank you. Your message is with us.";
    } catch {
      state.className = "state bad";
      state.textContent = "That didn't go through. Your text is still here, so please try again in a minute.";
    }
    send.disabled = false;
  };
}
