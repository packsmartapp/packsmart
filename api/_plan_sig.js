// "Email me this plan" (11 Dec 2026, B186, D58): the trip planner's plan is AI text that comes back from the reader's
// browser, so api/generate-plan.js signs the plan together with the trip details it was made for, and api/email-chat.js
// sends only a plan whose signature matches. Nobody can use our address to email text of their own.
// The key is PLAN_SIGN_SECRET when it is set, else the mail password (already on production and preview); an HMAC does
// not reveal its key.
import { createHmac, timingSafeEqual } from 'crypto';

const KEY = () => process.env.PLAN_SIGN_SECRET || process.env.EMAIL_PASSWORD || '';
export const tripOf = i => ({   // the trip details the plan was made for, exactly as the email will show them
  d: String((i && i.destination) || '').trim().slice(0, 80),
  s: /^\d{4}-\d{2}-\d{2}$/.test(String((i && i.startDate) || '')) ? String(i.startDate) : '',
  e: /^\d{4}-\d{2}-\d{2}$/.test(String((i && i.endDate) || '')) ? String(i.endDate) : '',
  a: String(parseInt((i && i.adults) || 0, 10) || 0).slice(0, 2),
  k: String(parseInt((i && i.kids) || 0, 10) || 0).slice(0, 2),
  m: /^[a-z]{1,12}$/.test(String((i && i.travelMode) || '')) ? String(i.travelMode) : '',
});
export function signPlan(trip, plan) {
  const k = KEY(); if (!k) return '';
  return createHmac('sha256', k).update('plan-mail:v1\n' + JSON.stringify([trip.d, trip.s, trip.e, trip.a, trip.k, trip.m, String(plan)])).digest('base64url');
}
export function planOk(trip, plan, sig) {
  const want = signPlan(trip, plan), got = String(sig || '');
  return !!want && want.length === got.length && timingSafeEqual(Buffer.from(want), Buffer.from(got));
}
