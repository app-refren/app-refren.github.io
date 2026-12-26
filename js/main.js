/* Refren landing page — interactions (no dependencies) */
(() => {
  "use strict";

  /* Contact form → Web3Forms → app.refren@gmail.com.
     Paste the Access Key from web3forms.com here (see README). This key is meant to be public:
     it can only send mail to the address it was created for. Empty = form shows the email fallback. */
  const WEB3FORMS_KEY = "e6adbfe3-9a7e-4b77-a453-268f932f9d58";
  const FORM_ENDPOINT = "https://api.web3forms.com/submit";

  /* Interface messages in the page's language (<html lang="uk"> or "en") */
  const EN = document.documentElement.lang === "en";
  const MSG = EN ? {
    invalid: "Please fill in your name, a valid email and a message.",
    notReady: "The form is still being set up. Write to us at app.refren@gmail.com.",
    sending: "Sending…",
    sent: "Thank you! We've received your message and will reply soon.",
    failed: "Couldn't send. Check your connection or write to app.refren@gmail.com."
  } : {
    invalid: "Заповніть, будь ласка, ім'я, коректний email і повідомлення.",
    notReady: "Форма ще налаштовується. Напишіть нам на app.refren@gmail.com.",
    sending: "Надсилаємо…",
    sent: "Дякуємо! Ми отримали ваше повідомлення й відповімо найближчим часом.",
    failed: "Не вдалося надіслати. Перевірте з'єднання або напишіть на app.refren@gmail.com."
  };

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---------- Start hero animations once fonts are ready ---------- */
  const start = () => requestAnimationFrame(() => document.documentElement.classList.add("is-loaded"));
  if (document.fonts && document.fonts.ready) {
    Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 800))]).then(start);
  } else {
    window.addEventListener("load", start);
  }

  const year = $("#year");
  if (year) year.textContent = new Date().getFullYear();

  /* ---------- Custom cursor ---------- */
  if (finePointer && !reduceMotion) {
    const cursor = $(".cursor");
    const dot = $(".cursor__dot");
    const ring = $(".cursor__ring");
    document.documentElement.classList.add("has-cursor");
    let mx = innerWidth / 2, my = innerHeight / 2, rx = mx, ry = my;
    let running = false;
    const loop = () => {
      rx += (mx - rx) * 0.16; ry += (my - ry) * 0.16;
      ring.style.transform = `translate3d(${rx}px, ${ry}px, 0)`;
      // stop when the ring has caught up, so nothing runs while the mouse is still
      if (Math.abs(mx - rx) + Math.abs(my - ry) > 0.3) requestAnimationFrame(loop); else running = false;
    };
    addEventListener("pointermove", (e) => {
      mx = e.clientX; my = e.clientY;
      dot.style.transform = `translate3d(${mx}px, ${my}px, 0)`;
      cursor.classList.remove("is-hidden");
      if (!running) { running = true; requestAnimationFrame(loop); }
    }, { passive: true });
    document.addEventListener("pointerleave", () => cursor.classList.add("is-hidden"));
    addEventListener("pointerdown", () => cursor.classList.add("is-down"));
    addEventListener("pointerup", () => cursor.classList.remove("is-down"));
    const interactive = "a, button, summary, label, [data-tilt]";
    const fields = "input, textarea, select";
    document.addEventListener("pointerover", (e) => {
      cursor.classList.toggle("is-hover", !!e.target.closest(interactive));
      cursor.classList.toggle("is-hidden", !!e.target.closest(fields));
    });
  }

  /* ---------- Hero: glow + gentle tilt follow the pointer ---------- */
  const hero = $(".hero");
  if (hero && finePointer && !reduceMotion) {
    const cards = $$("[data-tilt]", hero);
    const glow = $(".hero__glow", hero);
    hero.addEventListener("pointermove", (e) => {
      const r = hero.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width;
      const y = (e.clientY - r.top) / r.height;
      glow.style.transform = `translate3d(${e.clientX - r.left}px, ${e.clientY - r.top}px, 0)`;
      cards.forEach((c, i) => {
        const k = i ? 1 : -1;
        c.style.transform = `perspective(900px) rotateY(${(x - .5) * 6 * k}deg) rotateX(${-(y - .5) * 5}deg)`;
      });
    });
    hero.addEventListener("pointerleave", () => cards.forEach(c => (c.style.transform = "")));
  }

  /* Pause the drifting background once the hero is out of view */
  if (hero && "IntersectionObserver" in window) {
    new IntersectionObserver(([e]) => hero.classList.toggle("is-offscreen", !e.isIntersecting)).observe(hero);
  }

  /* ---------- Hero: rotating word ---------- */
  const rotator = $(".rotator");
  if (rotator) {
    const words = $$(".rotator__word", rotator);
    const fit = (w) => { rotator.style.width = w.offsetWidth + "px"; };
    let i = 0;
    const init = () => fit(words[0]);
    (document.fonts ? document.fonts.ready : Promise.resolve()).then(init);
    init();
    if (!reduceMotion) {
      setInterval(() => {
        const cur = words[i];
        i = (i + 1) % words.length;
        const next = words[i];
        cur.classList.remove("is-on"); cur.classList.add("is-out");
        next.classList.remove("is-out"); next.classList.add("is-on");
        fit(next);
        setTimeout(() => cur.classList.remove("is-out"), 700);
      }, 2600);
    }
    addEventListener("resize", () => fit(words[i]));
  }

  /* ---------- Nav: light over the hero, dark over the wine page ---------- */
  const nav = $("#nav");
  const burger = $(".nav__burger");
  let ticking = false;
  const onScroll = () => {
    const y = scrollY;
    nav.classList.toggle("is-scrolled", y > 10);
    const heroEnd = hero ? hero.offsetTop + hero.offsetHeight - nav.offsetHeight - 40 : 0;
    nav.classList.toggle("is-dark", y > heroEnd);
    ticking = false;
  };
  addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  const links = $$(".nav__links a");
  const sections = links.map(a => $(a.getAttribute("href"))).filter(Boolean);
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) links.forEach(a => a.classList.toggle("is-active", a.getAttribute("href") === `#${e.target.id}`));
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach(s => io.observe(s));
  }

  burger.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    burger.setAttribute("aria-expanded", String(open));
  });
  $$(".mobile-menu a").forEach(a => a.addEventListener("click", () => {
    nav.classList.remove("is-open");
    burger.setAttribute("aria-expanded", "false");
  }));

  /* ---------- Buttons that pre-select the form topic ---------- */
  const topic = $("#f-topic");
  $$("[data-topic]").forEach(a => a.addEventListener("click", () => {
    if (topic) topic.value = a.dataset.topic;
  }));

  /* ---------- FAQ: smooth open/close ---------- */
  $$(".faq__list details").forEach(d => {
    const summary = $("summary", d);
    const body = $(".faq__a", d);
    summary.addEventListener("click", (e) => {
      if (reduceMotion) return;
      e.preventDefault();
      if (d.open) {
        body.style.height = body.scrollHeight + "px";
        requestAnimationFrame(() => (body.style.height = "0px"));
        body.addEventListener("transitionend", () => { d.open = false; body.style.height = ""; }, { once: true });
      } else {
        d.open = true;
        body.style.height = "0px";
        requestAnimationFrame(() => (body.style.height = body.scrollHeight + "px"));
        body.addEventListener("transitionend", () => (body.style.height = ""), { once: true });
      }
    });
  });

  /* ---------- Contact form ---------- */
  const form = $("#contact-form");
  if (form) {
    const status = $("#form-status");
    const btn = $("button[type=submit]", form);
    const setStatus = (msg, kind) => {
      status.textContent = msg;
      status.className = "form__status" + (kind ? ` is-${kind}` : "");
    };
    const validate = () => {
      let ok = true;
      $$("[required]", form).forEach(el => {
        const valid = el.value.trim() !== "" && el.checkValidity();
        el.closest(".field").classList.toggle("is-invalid", !valid);
        el.setAttribute("aria-invalid", String(!valid));
        if (!valid) ok = false;
      });
      return ok;
    };
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (!validate()) { setStatus(MSG.invalid, "err"); return; }
      if (form.website.value) return; // honeypot filled → bot
      if (!WEB3FORMS_KEY) {
        setStatus(MSG.notReady, "err");
        return;
      }
      btn.disabled = true;
      setStatus(MSG.sending);
      try {
        const data = new FormData(form);
        data.delete("website");
        const topic = form.topic.options[form.topic.selectedIndex].text;
        data.append("access_key", WEB3FORMS_KEY);
        data.append("subject", `Refren · ${topic} · ${data.get("name")}`);
        data.append("from_name", EN ? "Refren website (EN)" : "Сайт Refren");
        const res = await fetch(FORM_ENDPOINT, {
          method: "POST",
          headers: { "Accept": "application/json" },
          body: data
        });
        const json = await res.json().catch(() => ({}));
        if (!res.ok || !json.success) throw new Error(res.status);
        form.reset();
        setStatus(MSG.sent, "ok");
      } catch {
        setStatus(MSG.failed, "err");
      } finally {
        btn.disabled = false;
      }
    });
  }
})();
