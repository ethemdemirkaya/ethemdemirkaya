// Profil README ziyaretçi sayacı.
//   GET /views.svg               -> sayacı 1 artırır, koyu kart döner
//   GET /views.svg?theme=light   -> açık tema kartı
//   GET /views.svg?peek=1        -> artırmadan gösterir (önizleme için)
// Sayı tek bir Durable Object'te tutulur, eşzamanlı ziyaretlerde kayıp olmaz.

const SEED = 2921; // eski komarev sayacının son değeri (2026-12-17)

const THEMES = {
  dark: { BG: "#0B0E14", PANEL: "#11151C", LINE: "#1F2630", TEXT: "#E6EDF3", MUTED: "#8B949E", DIM: "#5C6773", ACCENT: "#FF7A1A", GRID: "#FFFFFF", GRID_OP: ".04" },
  light: { BG: "#FFFFFF", PANEL: "#F6F8FA", LINE: "#D1D9E0", TEXT: "#1F2328", MUTED: "#59636E", DIM: "#818B98", ACCENT: "#E8590C", GRID: "#000000", GRID_OP: ".035" },
};
const SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Inter,Helvetica,Arial,sans-serif";
const MONO = "'JetBrains Mono',SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace";

export class Counter {
  constructor(state) {
    this.state = state;
  }

  async fetch(request) {
    const peek = new URL(request.url).searchParams.get("peek") === "1";
    let n = (await this.state.storage.get("n")) ?? SEED;
    if (!peek) {
      n += 1;
      await this.state.storage.put("n", n);
    }
    return new Response(String(n));
  }
}

function card(n, t) {
  const W = 1200, H = 96;
  const num = n.toLocaleString("en-US");
  // göz ikonu (24x24)
  const eye = `<svg x="40" y="34" width="28" height="28" viewBox="0 0 24 24"><g fill="none" stroke="${t.ACCENT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></g></svg>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${num} profile views">
<title>${num} profile views</title>
<defs>
<pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="${t.GRID}" stroke-opacity="${t.GRID_OP}"/></pattern>
<clipPath id="c"><rect width="${W}" height="${H}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="${W}" height="${H}" fill="${t.BG}"/><rect width="${W}" height="${H}" fill="url(#g)"/>
${eye}
<text x="84" y="44" font-family="${MONO}" font-size="15" letter-spacing="2.5" fill="${t.ACCENT}">PROFILE VIEWS</text>
<text x="84" y="70" font-family="${MONO}" font-size="17" fill="${t.DIM}">counted live · served by a Cloudflare Worker</text>
<text x="${W - 40}" y="64" text-anchor="end" font-family="${SANS}" font-size="44" font-weight="700" fill="${t.TEXT}" style="font-variant-numeric:tabular-nums">${num}</text>
</g>
<rect x=".5" y=".5" width="${W - 1}" height="${H - 1}" rx="16" fill="none" stroke="${t.LINE}"/>
</svg>`;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname !== "/views.svg") {
      return new Response("not found", { status: 404 });
    }
    const theme = THEMES[url.searchParams.get("theme")] ?? THEMES.dark;
    const stub = env.COUNTER.get(env.COUNTER.idFromName("profile"));
    // sadece gerçek görüntülemeler (GET) sayılır; HEAD ve ?peek=1 saymaz
    const peek = request.method !== "GET" || url.searchParams.get("peek") === "1";
    const n = Number(await (await stub.fetch(`https://counter/?peek=${peek ? 1 : 0}`)).text());

    return new Response(card(n, theme), {
      headers: {
        "content-type": "image/svg+xml; charset=utf-8",
        // GitHub'ın görsel proxy'si (camo) her ziyarette yeniden çeksin
        "cache-control": "no-cache, no-store, max-age=0, must-revalidate",
      },
    });
  },
};
