/* Luka — one small script for every page. No framework, no build step. */

/* ---------- Configuration: edit these ---------- */
const CONFIG = {
  whatsapp: "995597060888",              // country code + number, no "+"
  email: "lukazurashvili9@gmail.com",
  // Optional: a form service endpoint that accepts a JSON POST (for example https://formspree.io/f/XXXXXXX).
  // Empty = the form opens WhatsApp with the whole message already written, so nothing is ever lost.
  formEndpoint: "",
  social: {
    github: "https://github.com/lukazurash",
    linkedin: "",                        // e.g. "https://www.linkedin.com/in/your-name"
    instagram: "",                       // e.g. "https://www.instagram.com/your-name"
    facebook: "",
  },
};

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

/* ---------- Language: Georgian lives in the HTML, English in i18n.js; switching never reloads ---------- */
const KA = {};
$$("[data-i18n]").forEach((el) => (KA[el.dataset.i18n] ??= el.textContent));
$$("[data-i18n-html]").forEach((el) => (KA[el.dataset.i18nHtml] ??= el.innerHTML));
$$("[data-i18n-ph]").forEach((el) => (KA[el.dataset.i18nPh] ??= el.getAttribute("placeholder")));
$$("[data-i18n-aria]").forEach((el) => (KA[el.dataset.i18nAria] ??= el.getAttribute("aria-label")));
const KA_TITLE = document.title;
const KA_DESC = $('meta[name="description"]')?.content;

let lang = document.documentElement.lang === "en" ? "en" : "ka";
// English when chosen and available; otherwise the Georgian from the page, then Georgian strings used only by the script.
const t = (k) => (lang === "en" && window.EN?.[k] != null ? window.EN[k] : KA[k] ?? window.KA_JS?.[k] ?? window.EN?.[k] ?? k);

function applyLang() {
  document.documentElement.lang = lang;
  $$("[data-i18n]").forEach((el) => (el.textContent = t(el.dataset.i18n)));
  $$("[data-i18n-html]").forEach((el) => (el.innerHTML = t(el.dataset.i18nHtml))); // trusted strings from i18n.js only
  $$("[data-i18n-ph]").forEach((el) => el.setAttribute("placeholder", t(el.dataset.i18nPh)));
  $$("[data-i18n-aria]").forEach((el) => el.setAttribute("aria-label", t(el.dataset.i18nAria)));
  const page = document.body.dataset.page || "home";
  document.title = lang === "en" ? window.EN_META?.[page]?.title ?? KA_TITLE : KA_TITLE;
  const d = $('meta[name="description"]');
  if (d) d.content = lang === "en" ? window.EN_META?.[page]?.description ?? KA_DESC : KA_DESC;
  $$(".lang button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
  renderContact();
  clearErrors();
  placeIndicator();
}

$$(".lang button").forEach((b) =>
  b.addEventListener("click", () => {
    if (b.dataset.lang === lang) return;
    lang = b.dataset.lang;
    try { localStorage.setItem("lk-lang", lang); } catch {}
    const url = new URL(location.href);
    url.searchParams.delete("lang");
    history.replaceState(null, "", url);
    applyLang();
  }),
);

/* ---------- Navigation: background on scroll, active section indicator, mobile sheet ---------- */
const nav = $("#nav");
const onScroll = () => nav?.classList.toggle("scrolled", scrollY > 8);
addEventListener("scroll", onScroll, { passive: true });
onScroll();

const menu = $("#menu");
const ind = menu?.querySelector(".ind");
let current = null;
function placeIndicator() {
  if (!menu || !ind) return;
  const a = current && menu.querySelector(`a[href="#${current}"]`);
  $$("a", menu).forEach((x) => x.removeAttribute("aria-current"));
  if (!a) { ind.style.opacity = "0"; return; }
  a.setAttribute("aria-current", "true");
  ind.style.opacity = "1";
  ind.style.left = `${a.offsetLeft + 12}px`;
  ind.style.width = `${a.offsetWidth - 24}px`;
}
const sections = ["top", "work", "services", "about", "contact"].map((id) => document.getElementById(id)).filter(Boolean);
if (sections.length && "IntersectionObserver" in window) {
  const spy = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { current = e.target.id; placeIndicator(); } });
  }, { rootMargin: "-45% 0px -50% 0px" });
  sections.forEach((s) => spy.observe(s));
  addEventListener("resize", placeIndicator);
}

const burger = $(".burger");
const sheet = $("#sheet");
function setSheet(open) {
  if (!burger || !sheet) return;
  burger.setAttribute("aria-expanded", String(open));
  burger.setAttribute("aria-label", t(open ? "menuClose" : "menuOpen"));
  sheet.classList.toggle("open", open);
  document.body.style.overflow = open ? "hidden" : "";
  if (open) sheet.querySelector("a")?.focus();
}
burger?.addEventListener("click", () => setSheet(burger.getAttribute("aria-expanded") !== "true"));
sheet?.addEventListener("click", (e) => { if (e.target.closest("a")) setSheet(false); });
addEventListener("keydown", (e) => { if (e.key === "Escape" && sheet?.classList.contains("open")) { setSheet(false); burger.focus(); } });
matchMedia("(min-width: 901px)").addEventListener("change", (m) => { if (m.matches) setSheet(false); });

/* ---------- Scroll reveals ---------- */
if ("IntersectionObserver" in window && !calm) {
  const io = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
  }), { rootMargin: "0px 0px -10% 0px", threshold: 0.08 });
  $$(".reveal").forEach((el, i) => { el.style.transitionDelay = `${(i % 3) * 70}ms`; io.observe(el); });
  const steps = $("#steps");
  if (steps) new IntersectionObserver(([e], o) => { if (e.isIntersecting) { steps.classList.add("in"); o.disconnect(); } }, { threshold: 0.35 }).observe(steps);
} else {
  $$(".reveal").forEach((el) => el.classList.add("in"));
  $("#steps")?.classList.add("in");
}

/* ---------- Hero preview: cycles through the three projects; pauses on hover, off for reduced motion ---------- */
const show = $("#showcase");
if (show) {
  const imgs = $$(".screens img", show);
  const dots = $$(".dots button", show);
  const url = $("#showUrl");
  let i = 0, timer = 0;
  const go = (n) => {
    i = (n + imgs.length) % imgs.length;
    imgs.forEach((im, k) => im.classList.toggle("on", k === i));
    dots.forEach((d, k) => d.setAttribute("aria-pressed", String(k === i)));
    if (url) url.textContent = imgs[i].dataset.url;
  };
  const play = () => { if (!calm) { clearInterval(timer); timer = setInterval(() => go(i + 1), 4200); } };
  dots.forEach((d, k) => d.addEventListener("click", () => { go(k); play(); }));
  show.addEventListener("mouseenter", () => clearInterval(timer));
  show.addEventListener("mouseleave", play);
  document.addEventListener("visibilitychange", () => (document.hidden ? clearInterval(timer) : play()));
  play();
}

/* ---------- Contact links ---------- */
const ICONS = {
  wa: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.1-4.7-4.1-4.8-4.3-.1-.2-1.2-1.6-1.2-3s.7-2.2 1-2.5c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.7-.1l.9-1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>',
  em: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg>',
  github: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.4-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.7-.1-.3-.4-1.3.1-2.7 0 0 .8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.8-1 2.8-1 .5 1.4.2 2.4.1 2.7.6.7 1 1.6 1 2.7 0 3.9-2.3 4.7-4.6 5 .4.3.7.9.7 1.9V21c0 .3.2.6.7.5A10 10 0 0 0 12 2z"/></svg>',
  linkedin: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.7 4.8 6.1V21h-4v-5.4c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H9z"/></svg>',
  instagram: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
  facebook: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8V6.5c0-.7.2-1.2 1.2-1.2H17V2.2A23 23 0 0 0 14.4 2C11.8 2 10 3.6 10 6.4V8H7v3.4h3V22h4V11.4h3l.5-3.4z"/></svg>',
};
const waPretty = CONFIG.whatsapp.startsWith("995") ? `+995 ${CONFIG.whatsapp.slice(3).replace(/(\d{3})(\d{2})(\d{2})(\d{2})/, "$1 $2 $3 $4")}` : `+${CONFIG.whatsapp}`;
const waLink = (text) => `https://wa.me/${CONFIG.whatsapp}${text ? `?text=${encodeURIComponent(text)}` : ""}`;

function renderContact() {
  const direct = $("#direct");
  if (direct) {
    direct.innerHTML = [
      CONFIG.whatsapp && `<a class="btn btn-wa" href="${waLink(t("waHello"))}" target="_blank" rel="noopener">${ICONS.wa}<span>WhatsApp · ${waPretty}</span></a>`,
      CONFIG.email && `<a class="btn" href="mailto:${CONFIG.email}?subject=${encodeURIComponent(t("mailSubject"))}">${ICONS.em}<span>${CONFIG.email}</span></a>`,
    ].filter(Boolean).join("");
  }
  const socials = $("#socials");
  if (socials) {
    socials.innerHTML = Object.entries(CONFIG.social).filter(([, v]) => v)
      .map(([k, v]) => `<a href="${v}" target="_blank" rel="noopener" aria-label="${k[0].toUpperCase() + k.slice(1)}">${ICONS[k]}</a>`).join("");
  }
  const how = $("#how");
  if (how) how.textContent = CONFIG.formEndpoint ? t("howEndpoint") : t("howWhatsapp");
}

/* ---------- Contact form: real validation, then a real delivery ---------- */
const form = $("#form");
const result = $("#result");
const fields = { name: "e-name", email: "e-email", type: "e-type", message: "e-msg" };

function clearErrors() {
  if (!form) return;
  Object.entries(fields).forEach(([n, id]) => { form.elements[n].removeAttribute("aria-invalid"); $(`#${id}`).textContent = ""; });
}

function validate() {
  const v = Object.fromEntries(new FormData(form));
  const errs = {};
  if ((v.name || "").trim().length < 2) errs.name = t("errName");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test((v.email || "").trim())) errs.email = t("errEmail");
  if (!v.type) errs.type = t("errType");
  if ((v.message || "").trim().length < 20) errs.message = t("errMsg");
  clearErrors();
  Object.entries(errs).forEach(([n, msg]) => { form.elements[n].setAttribute("aria-invalid", "true"); $(`#${fields[n]}`).textContent = msg; });
  const first = Object.keys(errs)[0];
  if (first) form.elements[first].focus();
  return { ok: !first, v };
}

function summary(v) {
  const type = form.elements.type.selectedOptions[0]?.textContent ?? v.type;
  const budget = v.budget ? form.elements.budget.selectedOptions[0]?.textContent : t("bNone");
  return [`${t("waIntro")}`, "", `${t("lName")}: ${v.name.trim()}`, `${t("lEmail")}: ${v.email.trim()}`, `${t("lType")}: ${type}`, `${t("lBudget")}: ${budget}`, "", v.message.trim()].join("\n");
}

function showResult(kind, html) {
  result.className = `result ${kind}`;
  result.innerHTML = html;
}

form?.addEventListener("submit", async (e) => {
  e.preventDefault();
  result.className = "result";
  const { ok, v } = validate();
  if (!ok) return;
  if (v.website) { showResult("ok", t("okSent")); form.reset(); return; } // quietly ignore bots
  const btn = $("#submit");
  const text = summary(v);
  if (!CONFIG.formEndpoint) {
    // No form service configured: hand the finished message to WhatsApp (and offer email as a fallback).
    const win = window.open(waLink(text), "_blank");
    if (win) win.opener = null;
    const mail = `mailto:${CONFIG.email}?subject=${encodeURIComponent(t("mailSubject"))}&body=${encodeURIComponent(text)}`;
    showResult("ok", `${win ? t("okWhatsapp") : t("okWhatsappBlocked").replace("{wa}", waLink(text))} <a href="${mail}">${t("orEmail")}</a>`);
    return;
  }
  btn.setAttribute("aria-busy", "true");
  btn.querySelector("span").textContent = t("sending");
  try {
    const res = await fetch(CONFIG.formEndpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({ name: v.name.trim(), email: v.email.trim(), business: v.type, budget: v.budget || "not given", message: v.message.trim(), _subject: t("mailSubject"), language: lang }),
    });
    if (!res.ok) throw new Error(String(res.status));
    showResult("ok", t("okSent"));
    form.reset();
  } catch {
    showResult("bad", t("errSend").replace("{wa}", waLink(text)));
  } finally {
    btn.removeAttribute("aria-busy");
    btn.querySelector("span").textContent = t("send");
  }
});
// Fix errors as the visitor types, rather than only on submit.
form?.addEventListener("input", (e) => {
  const n = e.target.name;
  if (fields[n] && e.target.getAttribute("aria-invalid") === "true") { e.target.removeAttribute("aria-invalid"); $(`#${fields[n]}`).textContent = ""; }
});

applyLang();
