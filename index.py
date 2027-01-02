---
// Adresse qui reçoit les demandes : à modifier ici uniquement.
const email = "contact@helveticai.com";
const titre = "HelveticAI | L’intelligence artificielle au service de la performance financière";
const description = "HelveticAI aide les directions financières à automatiser leurs processus, analyser leurs données et fiabiliser leurs prévisions grâce à l’intelligence artificielle.";

const menu = [
  { label: "Solutions", href: "#solutions" },
  { label: "Cas d’usage", href: "#usages" },
  { label: "Pourquoi nous", href: "#pourquoi" },
  { label: "Notre approche", href: "#approche" },
  { label: "Questions", href: "#questions" },
];

const solutions = [
  {
    title: "Automatisation financière",
    description: "Confiez à l’IA les tâches administratives répétitives. Vos équipes gagnent du temps et les erreurs de saisie diminuent.",
    points: ["Lecture et saisie des factures", "Rapprochements bancaires", "Contrôles et relances"],
    icon: '<path d="M10 14h20M10 24h14M10 34h9"/><circle cx="35" cy="33" r="9"/><path d="m31 33 3 3 5-6"/>',
  },
  {
    title: "Analyse intelligente des données",
    description: "Exploitez vos données financières pour repérer plus tôt les tendances, les écarts et les opportunités.",
    points: ["Détection des écarts inhabituels", "Analyse des marges par activité", "Explication des variations"],
    icon: '<circle cx="21" cy="21" r="12"/><path d="m30 30 10 10M15 23l4-5 4 4 4-6"/>',
  },
  {
    title: "Business Intelligence",
    description: "Transformez vos données en tableaux de bord interactifs et en indicateurs que chacun comprend.",
    points: ["Indicateurs clés par service", "Tableaux de bord interactifs", "Rapports périodiques automatisés"],
    icon: '<path d="M8 40h32M13 40V27M22 40V17M31 40V23"/><path d="m11 17 9-8 9 6 10-8"/>',
  },
  {
    title: "Prévisions financières",
    description: "Anticipez votre activité grâce à des modèles prédictifs et préparez-vous à plusieurs scénarios.",
    points: ["Prévision de trésorerie", "Budgets et révisions en cours d’année", "Comparaison de scénarios"],
    icon: '<path d="M7 33l8-6 7 3"/><path d="M22 30 41 11v24Z" stroke-dasharray="3 3"/><path d="m22 30 19-7"/>',
  },
  {
    title: "Optimisation des processus",
    description: "Simplifiez vos circuits de validation et de clôture pour travailler plus vite et réduire vos coûts.",
    points: ["Analyse des étapes existantes", "Suppression des doubles saisies", "Circuits de validation plus courts"],
    icon: '<path d="M8 14h22a8 8 0 0 1 0 16H14"/><path d="m20 23-7 7 7 7"/><circle cx="8" cy="14" r="2"/>',
  },
  {
    title: "Aide à la décision",
    description: "Appuyez vos choix stratégiques sur des analyses pertinentes, chiffrées et présentées clairement.",
    points: ["Synthèses pour la direction", "Simulation d’investissements", "Mise en évidence des risques"],
    icon: '<path d="M24 42V26M24 26 11 14M24 26l13-12"/><path d="M11 22v-8h8M37 22v-8h-8"/>',
  },
];

const usages = [
  {
    role: "Direction financière",
    avant: "Les chiffres arrivent tard et de plusieurs fichiers.",
    apres: "Une synthèse réunit trésorerie, marge et budget, avec les points à examiner.",
    main: "les arbitrages et la stratégie",
  },
  {
    role: "Contrôle de gestion",
    avant: "Les commentaires d’écarts sont rédigés à la main chaque mois.",
    apres: "L’IA repère les écarts importants et prépare un premier commentaire.",
    main: "la relecture et l’interprétation",
  },
  {
    role: "Comptabilité",
    avant: "Saisies et rapprochements occupent une grande partie de la clôture.",
    apres: "Les cas courants sont traités automatiquement, les exceptions sont signalées.",
    main: "la validation des exceptions",
  },
  {
    role: "Trésorerie",
    avant: "La prévision est refaite dans un tableur à chaque changement.",
    apres: "La prévision s’actualise avec vos données et compare plusieurs scénarios.",
    main: "le choix des financements",
  },
];

const avantages = [
  { title: "Gain de temps et productivité", text: "Les tâches répétitives avancent sans intervention. Vos équipes se consacrent à l’analyse." },
  { title: "Réduction des coûts opérationnels", text: "Moins d’opérations manuelles, et moins de corrections à reprendre." },
  { title: "Fiabilité et précision des analyses", text: "Les données sont contrôlées avant d’être analysées." },
  { title: "Automatisation intelligente", text: "L’IA traite les cas courants et vous soumet ceux qui demandent un jugement." },
  { title: "Meilleure visibilité financière", text: "Vos indicateurs essentiels se lisent au même endroit." },
  { title: "Décisions basées sur les données", text: "Vous comparez des scénarios chiffrés avant de vous engager." },
];

const etapes = [
  { title: "Analyse de vos besoins financiers", text: "Nous étudions vos processus, vos données disponibles et vos objectifs." },
  { title: "Identification des opportunités", text: "Nous repérons les usages où l’IA vous apporte le plus et choisissons ensemble par lequel commencer." },
  { title: "Conception et intégration", text: "Nous construisons la solution sur un périmètre réduit, connectée à vos outils, puis la testons avec vos utilisateurs." },
  { title: "Déploiement et suivi", text: "Nous formons vos équipes, mesurons les résultats et ajustons la solution dans la durée." },
];

const questions = [
  { q: "Faut-il remplacer nos outils actuels ?", r: "Non. Nos solutions se connectent à vos systèmes existants. Nous vérifions les connexions possibles dès l’analyse de vos besoins." },
  { q: "L’IA prend-elle des décisions à notre place ?", r: "Non. Elle prépare les analyses, signale les écarts et compare les scénarios. Vos équipes valident et décident." },
  { q: "Où sont traitées nos données financières ?", r: "Nous vous aidons à choisir le modèle d’IA et son hébergement, local ou en ligne, selon vos exigences de confidentialité. Ce choix est fait avec vous avant toute mise en service." },
  { q: "Par où commencer ?", r: "Par un seul usage, sur un périmètre réduit : un rapport mensuel, un rapprochement ou une prévision de trésorerie, par exemple. Vous jugez du résultat avant d’aller plus loin." },
  { q: "Nos équipes doivent-elles connaître l’IA ?", r: "Non. La formation des utilisateurs fait partie du projet, avec des exemples tirés de leur travail quotidien." },
  { q: "Combien de temps et quel budget prévoir ?", r: "Cela dépend du nombre d’usages, de l’état de vos données et des outils à connecter. Nous vous donnons un calendrier et un budget après l’analyse de vos besoins." },
];
---

<!doctype html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{titre}</title>
  <meta name="description" content={description} />
  <meta name="theme-color" content="#071321" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="fr_FR" />
  <meta property="og:title" content={titre} />
  <meta property="og:description" content={description} />
</head>

<body>
  <a class="skip" href="#contenu">Aller au contenu</a>

  <header class="header">
    <a href="#accueil" class="logo" aria-label="HelveticAI, accueil">HELVETIC<span>AI.</span></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span class="sr">Menu</span><i></i><i></i></button>
    <nav id="menu" aria-label="Menu principal">
      {menu.map((m) => <a href={m.href}>{m.label}</a>)}
      <a href="#contact" class="button">Demander une démonstration</a>
    </nav>
  </header>

  <main id="contenu">
    <section class="hero" id="accueil">
      <div class="hero-content">
        <h1>L’intelligence artificielle au service de votre <span>performance financière.</span></h1>
        <p>
          Transformez vos données financières en décisions stratégiques grâce à des solutions
          intelligentes qui automatisent vos processus, optimisent vos performances et
          accélèrent votre croissance.
        </p>
        <div class="actions">
          <a href="#solutions" class="button">Découvrir nos solutions</a>
          <a href="#contact" class="button ghost">Demander une démonstration</a>
        </div>
      </div>

      <div class="visual">
        <div class="dashboard" role="group" aria-label="Exemple de tableau de bord financier">
          <div class="dash-top">
            <div><strong>Vue financière</strong><small>Données d’exemple</small></div>
            <fieldset class="scenarios">
              <legend class="sr">Scénario de prévision</legend>
              <label><input type="radio" name="scenario" id="sc0" value="0" /><span>Prudent</span></label>
              <label><input type="radio" name="scenario" id="sc1" value="1" checked /><span>Central</span></label>
              <label><input type="radio" name="scenario" id="sc2" value="2" /><span>Ambitieux</span></label>
            </fieldset>
          </div>
          <dl class="metrics">
            <div><dt>CA prévu, S1 2027</dt><dd data-k="ca">25,0 M CHF</dd></div>
            <div><dt>Marge EBITDA</dt><dd data-k="mg">18,4 %</dd></div>
            <div><dt>Trésorerie fin juin</dt><dd data-k="tr">6,4 M CHF</dd></div>
          </dl>
          <div class="chart">
            <div class="chart-head">
              <b>Chiffre d’affaires mensuel, en M CHF</b>
              <span class="keys"><span><i></i>Réalisé</span><span><i class="dash"></i>Prévision</span></span>
            </div>
            <svg role="img" aria-label="Chiffre d’affaires mensuel réalisé en 2026, puis prévision de janvier à juin 2027 avec sa fourchette."></svg>
            <div class="tip" aria-hidden="true"></div>
          </div>
        </div>
        <div class="alert-card">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4 2.500 20h19Z" /><path d="M12 10v5M12 17.500v.5" /></svg>
          <div><strong>Écart détecté en décembre</strong><small>Transport : 18 % au-dessus du budget</small></div>
        </div>
      </div>
    </section>

    <section class="band vision" id="vision">
      <h2>La finance de demain commence aujourd’hui.</h2>
      <div>
        <p class="lead">
          Nous aidons les entreprises à exploiter le potentiel de leurs données et des nouvelles
          technologies pour construire une gestion financière plus intelligente, agile et performante.
        </p>
        <p>
          Notre équipe réunit des spécialistes de la finance et de l’intelligence artificielle. Nous
          partons de vos enjeux, de vos données et de vos outils, avec trois exigences héritées de
          notre identité suisse : la sécurité, la précision et la fiabilité.
        </p>
      </div>
    </section>

    <section class="band" id="solutions">
      <div class="head">
        <h2>L’intelligence au cœur de vos performances</h2>
        <p>Six solutions, à adopter ensemble ou séparément selon vos priorités.</p>
      </div>
      <div class="solutions">
        {solutions.map((s) => (
          <article>
            <svg viewBox="0 0 48 48" aria-hidden="true" set:html={s.icon} />
            <h3>{s.title}</h3>
            <p>{s.description}</p>
            <ul>{s.points.map((p) => <li>{p}</li>)}</ul>
            <a href="#contact" data-sujet={s.title}>En parler avec nous<span class="sr"> : {s.title}</span></a>
          </article>
        ))}
      </div>
    </section>

    <section class="band light" id="usages">
      <div class="head">
        <h2>Ce qui change dans votre quotidien</h2>
        <p>L’IA prépare le travail. Vos équipes gardent la main sur ce qui compte.</p>
      </div>
      <div class="usages">
        {usages.map((u) => (
          <article>
            <h3>{u.role}</h3>
            <p><b>Aujourd’hui</b>{u.avant}</p>
            <p class="new"><b>Avec l’IA</b>{u.apres}</p>
            <p><b>Vous gardez</b>{u.main}</p>
          </article>
        ))}
      </div>
    </section>

    <section class="band" id="pourquoi">
      <div class="head"><h2>Pourquoi nous choisir ?</h2></div>
      <div class="why">
        {avantages.map((a) => <div><h3>{a.title}</h3><p>{a.text}</p></div>)}
      </div>
    </section>

    <section class="band teal" id="approche">
      <div class="head">
        <h2>Une démarche en quatre étapes</h2>
        <p>Chaque étape se termine par un point avec vous, avant de passer à la suivante.</p>
      </div>
      <ol class="steps">
        {etapes.map((e) => <li><h3>{e.title}</h3><p>{e.text}</p></li>)}
      </ol>
    </section>

    <section class="band faq" id="questions">
      <h2>Vos questions, nos réponses</h2>
      <div>
        {questions.map((f, i) => <details open={i === 0}><summary>{f.q}</summary><p>{f.r}</p></details>)}
      </div>
    </section>

    <section class="band contact" id="contact">
      <div>
        <h2>Et si l’IA devenait votre meilleur levier de performance financière ?</h2>
        <p class="lead">
          Construisons ensemble une nouvelle approche de votre performance. Une démonstration part de
          votre besoin : un tableau, un commentaire à rédiger, une prévision à fiabiliser.
        </p>
        <p>Vous préférez écrire directement ?<br /><a href={`mailto:${email}`}>{email}</a></p>
      </div>
      <form id="demande" data-email={email}>
        <p><label for="nom">Prénom et nom</label><input id="nom" name="nom" required autocomplete="name" /></p>
        <p><label for="entreprise">Entreprise</label><input id="entreprise" name="entreprise" required autocomplete="organization" /></p>
        <p class="wide">
          <label for="sujet">Sujet</label>
          <select id="sujet" name="sujet">
            <option>Je souhaite être conseillé</option>
            {solutions.map((s) => <option>{s.title}</option>)}
          </select>
        </p>
        <p class="wide"><label for="message">Votre besoin</label><textarea id="message" name="message" rows="5" required></textarea></p>
        <p class="wide"><button class="button" type="submit">Préparer mon e-mail</button></p>
        <p class="wide note" role="status">Votre messagerie s’ouvrira avec la demande déjà rédigée. Il vous restera à l’envoyer.</p>
      </form>
    </section>
  </main>

  <footer>
    <div>
      <a href="#accueil" class="logo" aria-label="HelveticAI, accueil">HELVETIC<span>AI.</span></a>
      <p>L’intelligence artificielle au service de la performance financière.</p>
    </div>
    <nav aria-label="Pied de page">
      {menu.map((m) => <a href={m.href}>{m.label}</a>)}
      <a href="#contact">Contact</a>
    </nav>
    <p class="legal">© 2027 HelveticAI. Tous droits réservés.</p>
  </footer>
</body>
</html>

<script>
  // @ts-nocheck
  const calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s) => document.querySelector(s);
  const fr = (n) => n.toLocaleString("fr-FR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });

  /* Menu mobile */
  const burger = $(".burger"), menu = $("#menu");
  const ouvre = (v) => { burger.setAttribute("aria-expanded", String(v)); menu.classList.toggle("open", v); };
  burger.addEventListener("click", () => ouvre(burger.getAttribute("aria-expanded") !== "true"));
  menu.addEventListener("click", (e) => { if (e.target.closest("a")) ouvre(false); });
  addEventListener("keydown", (e) => { if (e.key === "Escape" && menu.classList.contains("open")) { ouvre(false); burger.focus(); } });

  /* Tableau de bord : chiffres d'exemple */
  const MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."];
  const REEL = [3.6, 3.5, 3.8, 3.7, 3.9, 4.0, 3.7, 3.4, 4.0, 4.1, 4.2, 4.3];
  const SCENARIOS = [
    { p: [3.9, 3.7, 3.9, 3.8, 3.9, 4.0], mg: 17.2, tr: 5.1 },
    { p: [4.0, 3.9, 4.2, 4.1, 4.3, 4.5], mg: 18.4, tr: 6.4 },
    { p: [4.1, 4.1, 4.5, 4.5, 4.8, 5.1], mg: 19.3, tr: 7.2 },
  ];
  const svg = $(".chart > svg"), tip = $(".tip"), zone = $(".chart");
  const ecart = (i) => 0.14 + 0.1 * i;
  let cur = SCENARIOS[1], geo, anim;

  const dessine = () => {
    const W = svg.clientWidth, H = svg.clientHeight;
    if (!W) return;
    const g = 24, d = 36, h = 12, b = 26, N = 18;
    const x = (i) => g + (i * (W - g - d)) / (N - 1), y = (v) => h + ((6 - v) / 3) * (H - h - b);
    const pt = (v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`;
    geo = { x, y, N };
    const haut = [pt(4.3, 11), ...cur.p.map((v, i) => pt(v + ecart(i), 12 + i))];
    const bas = cur.p.map((v, i) => pt(v - ecart(i), 12 + i)).reverse();
    let s = "";
    for (let v = 3; v <= 6; v++) s += `<line x1="${g}" x2="${W - d}" y1="${y(v)}" y2="${y(v)}" stroke="#ffffff1c"/><text x="0" y="${y(v) + 4}">${v}</text>`;
    for (const i of [0, 6, 12]) s += `<text x="${x(i)}" y="${H - 5}" text-anchor="${i ? "middle" : "start"}">${MOIS[i % 12]}${W < 420 ? "" : i < 12 ? " 2026" : " 2027"}</text>`;
    s += `<path d="M${haut.join("L")}L${bas.join("L")}Z" fill="#42d9cf" fill-opacity=".2"/><line x1="${x(11)}" x2="${x(11)}" y1="${h}" y2="${H - b}" stroke="#ffffff4d"/>`;
    s += `<path d="M${REEL.map(pt).join("L")}" fill="none" stroke="#42d9cf" stroke-width="2.5" stroke-linejoin="round"/>`;
    s += `<path d="M${[pt(4.3, 11), ...cur.p.map((v, i) => pt(v, 12 + i))].join("L")}" fill="none" stroke="#42d9cf" stroke-width="2.5" stroke-dasharray="6 5"/>`;
    s += `<circle cx="${x(17)}" cy="${y(cur.p[5])}" r="5" fill="#42d9cf" stroke="#0f2336" stroke-width="2"/><text x="${x(17) + 10}" y="${y(cur.p[5]) + 5}" style="fill:#fff;font-weight:600">${fr(cur.p[5])}</text>`;
    s += `<line class="vise" y1="${h}" y2="${H - b}" stroke="#fff" visibility="hidden"/>`;
    svg.innerHTML = s;
    const k = (n, t) => { $(`[data-k=${n}]`).textContent = t; };
    k("ca", fr(cur.p.reduce((a, c) => a + c, 0)) + " M CHF");
    k("mg", fr(cur.mg) + " %");
    k("tr", fr(cur.tr) + " M CHF");
  };

  document.querySelectorAll(".scenarios input").forEach((r) => r.addEventListener("change", () => {
    const a = cur, z = SCENARIOS[+r.value], t0 = performance.now(), m = (p, q, t) => p + (q - p) * t;
    cancelAnimationFrame(anim);
    const pas = (t) => {
      const u = calme ? 1 : Math.min(1, Math.max(0, (t - t0) / 500)), e = 1 - (1 - u) ** 3;
      cur = { p: z.p.map((v, i) => m(a.p[i], v, e)), mg: m(a.mg, z.mg, e), tr: m(a.tr, z.tr, e) };
      dessine();
      if (u < 1) anim = requestAnimationFrame(pas);
    };
    anim = requestAnimationFrame(pas);
  }));
  svg.addEventListener("pointermove", (ev) => {
    if (!geo) return;
    const a = svg.getBoundingClientRect(), o = zone.getBoundingClientRect();
    const i = Math.max(0, Math.min(geo.N - 1, Math.round((ev.clientX - a.left - geo.x(0)) / (geo.x(1) - geo.x(0)))));
    const v = [...REEL, ...cur.p][i], e = ecart(i - 12), l = svg.querySelector(".vise");
    l.setAttribute("x1", geo.x(i)); l.setAttribute("x2", geo.x(i)); l.setAttribute("visibility", "visible");
    tip.textContent = `${MOIS[i % 12]} ${i < 12 ? 2026 : 2027} : ${fr(v)}` + (i < 12 ? "" : ` (de ${fr(v - e)} à ${fr(v + e)})`);
    const w = tip.offsetWidth / 2;
    tip.style.left = Math.max(w, Math.min(zone.clientWidth - w, a.left - o.left + geo.x(i))) + "px";
    tip.style.top = a.top - o.top + geo.y(v + (i < 12 ? 0 : e)) - 10 + "px";
    tip.style.opacity = "1";
  });
  svg.addEventListener("pointerleave", () => { tip.style.opacity = "0"; svg.querySelector(".vise")?.setAttribute("visibility", "hidden"); });
  const taille = new ResizeObserver(dessine);
  taille.observe(svg);

  /* « En parler avec nous » présélectionne le sujet du formulaire */
  document.querySelectorAll("[data-sujet]").forEach((a) => a.addEventListener("click", () => { $("#sujet").value = a.dataset.sujet; }));

  /* Formulaire : prépare un e-mail, sans serveur */
  const form = $("#demande");
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const d = Object.fromEntries(new FormData(form));
    const corps = `Bonjour,\n\n${d.message}\n\nSujet : ${d.sujet}\nEntreprise : ${d.entreprise}\n\n${d.nom}`;
    location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent("Demande de démonstration, " + d.entreprise)}&body=${encodeURIComponent(corps)}`;
    form.querySelector(".note").textContent = `Votre e-mail est prêt dans votre messagerie. Rien ne s'est ouvert ? Écrivez-nous à ${form.dataset.email}.`;
  });
</script>

<style is:global>
@font-face { font-family: "Schibsted Grotesk"; src: url("/fonts/schibsted-grotesk.woff2") format("woff2"); font-weight: 400 900; font-display: swap; }
:root { --nuit: #071321; --nuit2: #0b1a29; --carte: #0f2336; --tq: #42d9cf; --texte: #eaf2f7; --doux: #b3c2d1; --trait: #ffffff24; --g: max(20px, calc((100vw - 1240px) / 2)); }
*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 90px; }
body { margin: 0; overflow-x: clip; background: var(--nuit); color: var(--texte); font: 17px/1.6 "Schibsted Grotesk", "Segoe UI", Arial, sans-serif; color-scheme: dark; -webkit-font-smoothing: antialiased; }
h1, h2, h3, p, ul, ol, dl, dd, fieldset { margin: 0; padding: 0; border: 0; }
h1, h2, h3 { font-weight: 600; text-wrap: balance; }
h1 { font-size: clamp(2.3rem, 4.5vw, 3.9rem); line-height: 1.05; letter-spacing: -.032em; }
h1 span { color: var(--tq); }
h2 { font-size: clamp(1.9rem, 3.4vw, 2.9rem); line-height: 1.1; letter-spacing: -.024em; max-width: 20ch; }
h3 { font-size: 1.3rem; line-height: 1.25; letter-spacing: -.01em; }
p { text-wrap: pretty; }
a { color: inherit; }
:focus-visible { outline: 3px solid var(--tq); outline-offset: 3px; border-radius: 4px; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.skip { position: absolute; left: -9999px; z-index: 30; background: #fff; color: var(--nuit); padding: 12px 18px; }
.skip:focus { left: 12px; top: 12px; }
.button { display: inline-flex; align-items: center; justify-content: center; min-height: 50px; padding: 12px 22px; border: 1.5px solid var(--tq); border-radius: 6px; background: var(--tq); color: var(--nuit); font: inherit; font-size: 1rem; font-weight: 600; line-height: 1.25; text-decoration: none; cursor: pointer; transition: background-color .2s, border-color .2s, color .2s; }
.button:hover { background: #fff; border-color: #fff; }
.button.ghost { background: transparent; color: #fff; border-color: #ffffff70; }
.button.ghost:hover { border-color: var(--tq); color: var(--tq); }

/* En-tête */
.header { position: sticky; top: 0; z-index: 20; display: flex; align-items: center; justify-content: space-between; gap: 28px; padding: 14px var(--g); background: var(--nuit); border-bottom: 1px solid var(--trait); }
.logo { font-size: 1.35rem; font-weight: 800; letter-spacing: .02em; text-decoration: none; color: #fff; }
.logo span { color: var(--tq); }
.header nav { display: flex; align-items: center; gap: 28px; }
.header nav a:not(.button) { padding: 10px 0; color: var(--doux); text-decoration: none; font-size: 1rem; }
.header nav a:not(.button):hover { color: var(--tq); }
.header .button { min-height: 44px; padding: 9px 17px; }
.burger { display: none; width: 46px; height: 46px; border: 0; background: none; cursor: pointer; padding: 0; }
.burger i { display: block; width: 24px; height: 2px; margin: 7px auto; background: #fff; transition: transform .2s; }
.burger[aria-expanded="true"] i:nth-of-type(1) { transform: translateY(4.5px) rotate(45deg); }
.burger[aria-expanded="true"] i:nth-of-type(2) { transform: translateY(-4.5px) rotate(-45deg); }
@media (max-width: 1079px) {
  .burger { display: block; }
  .header nav { display: none; position: absolute; inset: 100% 0 auto; flex-direction: column; align-items: stretch; gap: 0; padding: 12px var(--g) 28px; background: var(--nuit); border-bottom: 1px solid var(--trait); max-height: calc(100dvh - 76px); overflow: auto; }
  .header nav.open { display: flex; }
  .header nav a:not(.button) { padding: 14px 0; font-size: 1.2rem; color: #fff; border-bottom: 1px solid var(--trait); }
  .header nav .button { margin-top: 20px; min-height: 50px; }
}

/* Ouverture */
.hero { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.08fr); align-items: center; gap: 56px; padding: clamp(44px, 6vw, 88px) var(--g) clamp(72px, 8vw, 112px); background: radial-gradient(70% 90% at 82% 42%, #12405a 0, #0b2338 45%, var(--nuit) 100%); }
.hero-content p { margin-top: 26px; max-width: 54ch; font-size: 1.125rem; color: #cbd8e4; }
.actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 32px; }
.visual { position: relative; padding-bottom: 44px; min-width: 0; }
.dashboard { background: var(--carte); border: 1px solid #ffffff2e; border-radius: 12px; box-shadow: 0 36px 70px -24px #000000b3; }
.dash-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; padding: 16px 22px; }
.dash-top strong { display: block; font-size: 1.1rem; line-height: 1.3; }
.dash-top small { color: var(--doux); font-size: .875rem; }
.scenarios { display: flex; background: #ffffff14; border-radius: 7px; padding: 3px; }
.scenarios label { position: relative; flex: 1; }
.scenarios input { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: pointer; }
.scenarios span { display: flex; align-items: center; justify-content: center; min-height: 38px; padding: 0 12px; border-radius: 5px; font-size: .9375rem; transition: background-color .2s, color .2s; }
.scenarios input:checked + span { background: var(--tq); color: var(--nuit); font-weight: 600; }
.scenarios input:focus-visible + span { outline: 3px solid #fff; }
.metrics { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-block: 1px solid var(--trait); }
.metrics div { padding: 14px 10px 14px 22px; }
.metrics div + div { border-left: 1px solid var(--trait); padding-left: 18px; }
.metrics dt { font-size: .875rem; line-height: 1.35; color: var(--doux); }
.metrics dd { font-size: clamp(1.15rem, 1.9vw, 1.6rem); font-weight: 600; letter-spacing: -.02em; white-space: nowrap; }
.chart { position: relative; padding: 16px 22px 40px; }
.chart-head { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 2px 18px; margin-bottom: 8px; font-size: .9375rem; }
.chart-head b { font-weight: 600; }
.keys { display: flex; gap: 16px; color: var(--doux); font-size: .875rem; }
.keys i { display: inline-block; width: 20px; margin-right: 6px; vertical-align: middle; border-top: 2.5px solid var(--tq); }
.keys i.dash { border-top-style: dashed; }
.chart > svg { display: block; width: 100%; height: 230px; font-size: 13px; touch-action: pan-y; }
.chart > svg text { fill: var(--doux); }
.tip { position: absolute; transform: translate(-50%, -100%); padding: 6px 11px; border-radius: 6px; background: #fff; color: var(--nuit); font-size: .875rem; white-space: nowrap; pointer-events: none; opacity: 0; transition: opacity .12s; }
.alert-card { position: absolute; left: -22px; bottom: 0; display: flex; align-items: center; gap: 14px; padding: 14px 20px; border-radius: 10px; background: #eaf2f7; color: var(--nuit); box-shadow: 0 18px 36px -12px #000000a6; }
.alert-card svg { width: 30px; flex: none; fill: none; stroke: #0b6e73; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.alert-card strong, .alert-card small { display: block; line-height: 1.35; }
.alert-card strong { font-size: 1rem; }
.alert-card small { font-size: .9rem; color: #3d5266; }
@media (max-width: 1079px) { .hero { grid-template-columns: minmax(0, 1fr); } .alert-card { left: 16px; } }
@media (max-width: 519px) { .metrics { grid-template-columns: minmax(0, 1fr); } .metrics div { display: flex; justify-content: space-between; align-items: baseline; padding: 9px 18px; } .metrics div + div { border-left: 0; border-top: 1px solid var(--trait); padding-left: 18px; } .dash-top, .chart { padding-inline: 18px; } .scenarios { width: 100%; } .alert-card { left: 0; right: 0; } .hero .button { width: 100%; } }

/* Sections */
.band { padding: clamp(64px, 8vw, 116px) var(--g); }
.head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: end; gap: 16px 48px; margin-bottom: clamp(32px, 4vw, 52px); }
.head p { max-width: 42ch; color: var(--doux); font-size: 1.125rem; }
.lead { font-size: clamp(1.15rem, 1.7vw, 1.4rem); line-height: 1.5; }
.vision { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 28px 64px; background: var(--nuit2); border-block: 1px solid var(--trait); }
.vision p + p { margin-top: 20px; max-width: 64ch; color: var(--doux); }

.solutions { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
.solutions article { display: flex; flex-direction: column; padding: 30px 28px 24px; background: var(--carte); border: 1px solid var(--trait); border-radius: 10px; transition: border-color .2s, background-color .2s; }
.solutions article:hover { border-color: var(--tq); background: #132b42; }
.solutions svg { width: 52px; height: 52px; fill: none; stroke: var(--tq); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.solutions h3 { margin-top: 20px; }
.solutions p { margin-top: 10px; color: var(--doux); }
.solutions ul { list-style: none; margin: 18px 0 22px; border-top: 1px solid var(--trait); }
.solutions li { padding: 9px 0; border-bottom: 1px solid var(--trait); font-size: 1rem; }
.solutions a { margin-top: auto; align-self: start; padding: 8px 0; color: var(--tq); font-weight: 600; text-underline-offset: 5px; text-decoration-thickness: 1px; }
.solutions a:hover { color: #fff; }

.light { background: #eaf2f7; color: var(--nuit); }
.light .head p { color: #3d5266; }
.usages article { display: grid; grid-template-columns: 1.1fr 1.3fr 1.6fr 1fr; gap: 12px 36px; padding: 26px 0; border-top: 1px solid #9fb4c6; }
.usages article > * { min-width: 0; }
.usages h3 { font-size: 1.45rem; }
.usages b { display: block; font-size: .9rem; font-weight: 600; color: #3d5266; margin-bottom: 3px; }
.usages .new { font-weight: 600; }
.usages .new b { color: #0b6e73; }

.why { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 64px; }
.why div { padding: 26px 0; border-top: 1px solid #ffffff40; }
.why h3 { font-size: clamp(1.35rem, 2vw, 1.7rem); color: var(--tq); }
.why p { margin-top: 8px; color: #cbd8e4; max-width: 52ch; }

.teal { background: var(--tq); color: var(--nuit); }
.teal .head p { color: #0b2b3c; }
.teal :focus-visible { outline-color: var(--nuit); }
.steps { list-style: none; counter-reset: n; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 32px; }
.steps li { counter-increment: n; border-top: 3px solid var(--nuit); padding-top: 16px; }
.steps li::before { content: counter(n); display: block; margin-bottom: 16px; font-size: 3.4rem; font-weight: 600; line-height: 1; letter-spacing: -.04em; }
.steps p { margin-top: 8px; color: #0b2b3c; }

.faq { display: grid; grid-template-columns: minmax(0, 4fr) minmax(0, 8fr); gap: 28px 64px; }
.faq details { border-top: 1px solid #ffffff40; }
.faq details:last-child { border-bottom: 1px solid #ffffff40; }
.faq summary { display: flex; justify-content: space-between; align-items: center; gap: 20px; padding: 20px 0; font-size: 1.2rem; font-weight: 600; cursor: pointer; list-style: none; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: ""; flex: none; width: 11px; height: 11px; margin-right: 4px; border: solid var(--tq); border-width: 0 2.5px 2.5px 0; transform: translateY(-3px) rotate(45deg); transition: transform .2s; }
.faq details[open] summary::after { transform: translateY(3px) rotate(225deg); }
.faq details p { padding-bottom: 24px; max-width: 64ch; color: var(--doux); }

.contact { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 44px 72px; align-items: start; background: #12344a; }
.contact .lead { margin: 22px 0 28px; color: #d5e2ec; }
.contact div a { color: var(--tq); font-weight: 600; text-underline-offset: 4px; overflow-wrap: anywhere; }
form { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; padding: clamp(20px, 3vw, 34px); background: #fff; color: var(--nuit); border-radius: 12px; color-scheme: light; }
.wide { grid-column: 1 / -1; }
label { display: block; font-weight: 600; }
form label { margin-bottom: 6px; font-size: 1rem; }
form :is(input, select, textarea) { display: block; width: 100%; min-height: 50px; padding: 11px 14px; border: 1.5px solid #7f95a8; border-radius: 6px; background: #fff; color: var(--nuit); font: inherit; font-size: 1rem; }
form textarea { resize: vertical; }
form :is(input, select, textarea):focus { outline: 3px solid #42d9cf80; border-color: #0b6e73; }
form .button { background: var(--nuit); border-color: var(--nuit); color: #fff; }
form .button:hover { background: #12344a; border-color: #12344a; }
.note { font-size: .9375rem; color: #3d5266; }

footer { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 32px 64px; padding: 52px var(--g) 36px; }
footer div p { margin-top: 10px; max-width: 36ch; color: var(--doux); }
footer nav { columns: 2; }
footer nav a { display: block; padding: 7px 0; color: var(--texte); text-decoration: none; }
footer nav a:hover { color: var(--tq); }
.legal { grid-column: 1 / -1; padding-top: 22px; border-top: 1px solid var(--trait); color: var(--doux); font-size: .9375rem; }

@media (max-width: 959px) { .solutions, .steps { grid-template-columns: repeat(2, minmax(0, 1fr)); } .usages article { grid-template-columns: repeat(2, minmax(0, 1fr)); } .usages h3 { grid-column: 1 / -1; } .contact { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 699px) { .vision, .faq, .why, .solutions, .steps, footer { grid-template-columns: minmax(0, 1fr); } .usages article { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 479px) { form { grid-template-columns: minmax(0, 1fr); } form .button { width: 100%; } }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } *, *::before, *::after { animation: none !important; transition: none !important; } }
</style>
