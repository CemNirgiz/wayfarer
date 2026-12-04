import istanbul from '../data/istanbul.json';
import visa from '../data/visa.json';
import { loc, type Lang } from '../i18n/ui';

// Yeni şehir: src/data/<slug>.json oluştur, buraya ekle ve cities.json'da "live": true yap.
export const guides: Record<string, typeof istanbul> = { istanbul };

export type Guide = typeof istanbul;

/** Rehberdeki yerleri seçili dile çevirir (tarayıcıya giden küçük veri). */
export function localPlaces(g: Guide, lang: Lang) {
  return Object.fromEntries(
    Object.entries(g.places).map(([id, p]) => [
      id,
      {
        name: loc(p.name, lang),
        info: loc(p.info, lang),
        lat: p.lat,
        lng: p.lng,
        tips: ((p as { tips?: Record<Lang, string>[] }).tips ?? []).map((x) => loc(x, lang)),
      },
    ]),
  );
}

export function localDays(g: Guide, lang: Lang) {
  return g.days.map((d) => ({ title: loc(d.title, lang), stops: d.stops }));
}

/** Günün duraklarını sırayla gösteren Google Maps yol tarifi linki. */
export function gmapsRoute(g: Guide, dayIndex: number): string {
  const pts = g.days[dayIndex].stops.map((s) => {
    const p = g.places[s.id as keyof typeof g.places];
    return `${p.lat},${p.lng}`;
  });
  const q = new URLSearchParams({ api: '1', origin: pts[0], destination: pts[pts.length - 1] });
  if (pts.length > 2) q.set('waypoints', pts.slice(1, -1).join('|'));
  return `https://www.google.com/maps/dir/?${q.toString()}`;
}

/** Vize verisindeki pasaportlar, seçili dilde ülke adıyla. */
export function passports(lang: Lang) {
  const names = new Intl.DisplayNames([lang], { type: 'region' });
  return Object.keys(visa)
    .filter((k) => !k.startsWith('_'))
    .map((code) => ({ code, name: names.of(code) ?? code }))
    .sort((a, b) => a.name.localeCompare(b.name, lang));
}

export { visa };
