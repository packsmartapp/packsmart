// "Email me the bloom table" on the cherry blossom article (kind: 'sakura', 11 Dec 2026, B178, D58: a reader may email
// themselves what they used on the site). Every fact here is copied from /blog/japan-cherry-blossoms-2027 (w156) and
// tools/sakura_2027.json; tools/w176_sakura_email.py fails if a row or a line is no longer on the page, so the email
// never says something the page does not. No prices. The partner step is separate and labelled.
// Not an endpoint: the file name starts with "_".

export const CHECKED = '5 December 2026';   // JMA's averages and 2026 dates, and JNTO, as the page says

// city, first bloom (average 1991-2020), full bloom (average), first bloom 2026, full bloom 2026 (JMA)
export const ROWS = [
  ['Fukuoka', '22 Mar', '31 Mar', '24 Mar', '3 Apr'], ['Kochi', '22 Mar', '30 Mar', '16 Mar', '31 Mar'],
  ['Tokyo', '24 Mar', '31 Mar', '19 Mar', '28 Mar'], ['Nagoya', '24 Mar', '2 Apr', '17 Mar', '30 Mar'],
  ['Hiroshima', '25 Mar', '3 Apr', '19 Mar', '30 Mar'], ['Kyoto', '26 Mar', '4 Apr', '23 Mar', '30 Mar'],
  ['Osaka', '27 Mar', '4 Apr', '26 Mar', '3 Apr'], ['Nara', '28 Mar', '4 Apr', '24 Mar', '31 Mar'],
  ['Kanazawa', '3 Apr', '8 Apr', '29 Mar', '3 Apr'], ['Sendai', '8 Apr', '13 Apr', '31 Mar', '4 Apr'],
  ['Nagano', '11 Apr', '16 Apr', '31 Mar', '6 Apr'], ['Aomori', '22 Apr', '26 Apr', '13 Apr', '16 Apr'],
  ['Hakodate', '28 Apr', '2 May', '18 Apr', '20 Apr'], ['Sapporo', '1 May', '6 May', '18 Apr', '24 Apr']];

// the 14 cities of the page's tracker ("Where will they be blooming on my dates?"), the same test: a city counts when
// its average first bloom is on or before the reader's last day and its average full bloom on or after the first
export const TRACKER = ['Fukuoka', 'Kochi', 'Tokyo', 'Nagoya', 'Hiroshima', 'Kyoto', 'Osaka', 'Nara', 'Kanazawa', 'Sendai', 'Nagano', 'Aomori', 'Hakodate', 'Sapporo'];

// [bold lead, text] lines, each on the page as "<strong>lead</strong> text"
export const MEANS = [
  ['What the dates mean:', '“first bloom” is the first day five or six flowers are open on the city’s sample tree; “full bloom” is the first day about 80% of its buds are open. The tree is mostly a Somei-yoshino; Tokyo’s stands at Yasukuni Shrine.'],
  ['From first to full bloom:', 'about 7 to 9 days from Fukuoka to Nara on these averages, and about 4 to 5 days in the north.'],
  ['Okinawa', 'has a different tree, the hikanzakura, which opens in mid-January (Naha on average 16 January, full bloom 4 February).']];
export const PLAN = [
  ['Last year was early:', 'in 2026 Tokyo opened on 19 March, five days before average (Japan Meteorological Agency), so allow for either.'],
  ['Book ahead:', 'Shinjuku Gyoen may need booking on sakura weekends, and the Japan Mint’s cherry walk in Osaka was booking only in 2026.'],
  ['Rules:', 'no saving spots with an empty sheet, no alcohol at Shinjuku Gyoen, take your rubbish home.'],
  ['Later in spring:', 'Hirosaki’s festival runs from 16 April to 5 May 2027.']];
export const FORECAST = [
  ['The Japan Meteorological Agency does not forecast.', 'It forecast every spring from 1955 and stopped from 2010, it said in December 2009, because private forecasters offer the same; it still observes and reports the real dates.'],
  ['JNTO', 'publishes a forecast each spring from the Japan Weather Association. On 5 December 2026 its page still showed 2026 and gave no date for 2027. Forecasts change with the weather.']];

const M = { Jan: 1, Feb: 2, Mar: 3, Apr: 4, May: 5 };
const iso = s => { const [d, m] = s.split(' '); return '2027-' + String(M[m]).padStart(2, '0') + '-' + String(d).padStart(2, '0'); };
const nice = s => { const [y, m, d] = s.split('-').map(Number); return d + ' ' + ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][m]; };

// the reader's dates from the tracker (?sk=2027-03-28_2027-04-05) -> {when, hit[]} or null
export function onDates(sk) {
  const m = /^(2027-\d\d-\d\d)_(2027-\d\d-\d\d)$/.exec(String(sk || ''));
  if (!m) return null;
  let [a, b] = [m[1], m[2]]; if (b < a) [a, b] = [b, a];
  const hit = ROWS.filter(r => TRACKER.includes(r[0]) && iso(r[1]) <= b && iso(r[2]) >= a).map(r => r[0]);
  return { a, b, when: nice(a) + ' to ' + nice(b), hit };
}
