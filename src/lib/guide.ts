import istanbul from '../data/istanbul.json';
import paris from '../data/paris.json';
import visa from '../data/visa.json';
import { loc, url, type Lang, type L } from '../i18n/ui';

// Her metin alanı ya üç dilli bir nesne ya da dilden bağımsız bir yazıdır.
type T = L | string;
interface Place { name: T; info: T; lat: number; lng: number; tips: T[] }
interface Day { title: T; color: string; duration: T; stops: { id: string; time: string }[] }
interface Item { id: string; name: T; note: T; spot: string }
interface Row { k: T; v: T }
interface Link { name: string; url: string }

export interface Guide {
  checked: string;
  center: number[];
  places: Record<string, Place>;
  days: Day[];
  stats: { value: T; label: T }[];
  budget: { level: number; title: T; note: T };
  costs: Row[];
  transport: {
    airports: { icon: string; name: T; detail: T; more: T; links: Link[] }[];
    card: { name: string; note: T; rows: Row[]; more: T; links: Link[] };
  };
  longStay: T;
  eat: Item[];
  buy: Item[];
  safety: { level: number; title: T; note: T; traps: { icon: string; name: T; note: T; tag: string }[] };
  facts: { label: T; value: T; note: T }[];
  events: { month: number; day?: number; name: T; note: T; tag: T }[];
  eventsNote: T;
  areas: { name: T; sub: T; color: string; price: T; tags: T[]; note: T; link: string }[];
  areasNote: T;
  tours: { img: string; tag: T; name: T; chips: T[]; fits: T; duration: T; link: string }[];
  car: { need: number; title: T; note: T; rows: Row[]; link: string };
  sources: { name: string; url: string }[];
}

// Yeni şehir: src/data/<slug>.json oluştur (scripts/content/), buraya ekle, cities.json'a yaz.
export const guides: Record<string, Guide> = { istanbul, paris } as Record<string, Guide>;

export const img = (city: string, id: string) => url(`img/${city}/${id}.svg`);

/** Rehberdeki yerleri seçili dile çevirir (tarayıcıya giden küçük veri). */
export function localPlaces(city: string, g: Guide, lang: Lang) {
  return Object.fromEntries(
    Object.entries(g.places).map(([id, p]) => [
      id,
      {
        name: loc(p.name, lang),
        info: loc(p.info, lang),
        lat: p.lat,
        lng: p.lng,
        tips: p.tips.map((x) => loc(x, lang)),
        img: img(city, id),
      },
    ]),
  );
}

export function localDays(g: Guide, lang: Lang) {
  return g.days.map((d) => ({ title: loc(d.title, lang), stops: d.stops }));
}

/** Günün duraklarını sırayla gösteren Google Maps yol tarifi linki. */
export function gmapsRoute(g: Guide, dayIndex: number): string {
  const pts = g.days[dayIndex].stops.map((s) => `${g.places[s.id].lat},${g.places[s.id].lng}`);
  const q = new URLSearchParams({ api: '1', origin: pts[0], destination: pts[pts.length - 1] });
  if (pts.length > 2) q.set('waypoints', pts.slice(1, -1).join('|'));
  return `https://www.google.com/maps/dir/?${q.toString()}`;
}

export const gsearch = (q: string) => `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(q)}`;

/** "2026-12" -> "Dec 2026" / "Ara 2026" / "дек. 2026 г." */
export const monthYear = (ym: string, lang: Lang) =>
  new Intl.DateTimeFormat(lang, { month: 'short', year: 'numeric' }).format(new Date(`${ym}-01T12:00:00`));

/** Vize verisindeki pasaportlar, seçili dilde ülke adıyla. */
export function passports(lang: Lang) {
  const names = new Intl.DisplayNames([lang], { type: 'region' });
  return Object.keys(visa)
    .filter((k) => !k.startsWith('_'))
    .map((code) => ({ code, name: names.of(code) ?? code }))
    .sort((a, b) => a.name.localeCompare(b.name, lang));
}

export { visa };
