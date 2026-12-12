/* Packy's home page tour (B200, 12 Dec 2026, owner: "bring the Packy character to life").
   A visitor taps "Take the 30-second tour"; Packy points at four parts of the page in turn,
   with captions (works with the sound off) and Packy's voice (B201: public/audio/packy-tour-<n>.mp3,
   made with tools/packy_voice.py; a voice button turns it off, remembered on this browser). With the voice on,
   each step moves on by itself a moment after Packy finishes. The last step opens the planner.
   Hand-written (not generated); tools/w180_home_map.py adds the button and loads this file with ?v=<hash>.
   GA4: home_tour with step = start | 1..4 | finish | close | plan | voice_on | voice_off. */
(function () {
  var btn = document.getElementById('hmTour');
  if (!btn) return;

  var FACE = '<svg viewBox="0 0 64 64" aria-hidden="true"><g transform="translate(1.6 1.6) scale(.95)">' +
    '<rect x="12" y="18" width="40" height="38" rx="7" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>' +
    '<g class="ht-eyes"><circle cx="25" cy="34" r="2.6" fill="#1f2937"/><circle cx="39" cy="34" r="2.6" fill="#1f2937"/></g>' +
    '<path class="ht-mouth" d="M27.5 41q4.5 3.5 9 0" fill="none" stroke="#1f2937" stroke-width="3" stroke-linecap="round"/>' +
    '<circle cx="20" cy="40" r="2.4" fill="#ff8fa3"/><circle cx="44" cy="40" r="2.4" fill="#ff8fa3"/></g></svg>';

  var STEPS = [
    { el: '#hmStage', pad: 6,
      t: 'Hi, I\u2019m Packy!',
      d: 'This map is where trips start. Tap any country with a green dot for its packing list, itinerary and what to know before you go.' },
    { el: '.hm-chipjp', pad: 8,
      t: 'Japan is our biggest guide',
      d: 'Tap Japan to zoom in on the airports, stations, cities and day trips, each with its own guide.' },
    { el: '.hm-search', pad: 8,
      t: 'Know where you\u2019re going?',
      d: 'Type a country, or a city in Japan, and jump straight to its guide.' },
    { el: '#plan', pad: 0,
      t: 'Or let me draft your whole trip',
      d: 'Tell me where, when and who\u2019s going. You get one plan with packing, weather and things to do, and you can email it to yourself. No sign-up.',
      last: true }
  ];

  var css = '' +
    '.ht-ov{position:fixed;inset:0;z-index:200}' +
    '.ht-spot{position:fixed;z-index:201;border-radius:18px;box-shadow:0 0 0 9999px rgba(10,10,28,.62);pointer-events:none;transition:top .35s ease,left .35s ease,width .35s ease,height .35s ease}' +
    '.ht-spot:after{content:"";position:absolute;inset:-3px;border-radius:inherit;border:2px solid #00C9A7;animation:htRing 2s ease-out infinite}' +
    '@keyframes htRing{0%{box-shadow:0 0 0 0 rgba(0,201,167,.5)}80%,100%{box-shadow:0 0 0 14px rgba(0,201,167,0)}}' +
    '.ht-box{position:fixed;z-index:202;width:340px;max-width:calc(100vw - 24px);background:#fff;color:#0f0f23;border-radius:20px;padding:16px 16px 14px;box-shadow:0 24px 60px rgba(0,0,0,.4);font-family:"DM Sans",sans-serif;transition:top .35s ease,left .35s ease}' +
    '.ht-hd{display:flex;align-items:center;gap:10px;margin:0 28px 6px 0}' +
    '.ht-face{flex:0 0 52px;height:52px;animation:htBob 2.4s ease-in-out infinite}' +
    '.ht-face svg{width:100%;height:100%}' +
    '.ht-eyes{transform-origin:32px 34px;animation:htBlink 4s infinite}' +
    '@keyframes htBob{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-4px) rotate(3deg)}}' +
    '@keyframes htBlink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}' +
    '.ht-t{font-size:1.12rem;font-weight:700;letter-spacing:-.01em;line-height:1.2;margin:0}' +
    '.ht-n{font-size:.78rem;color:#6b7280;margin:2px 0 0}' +
    '.ht-d{font-size:.98rem;line-height:1.45;margin:4px 0 14px;color:#333}' +
    '.ht-ft{display:flex;align-items:center;gap:8px}' +
    '.ht-dots{display:flex;gap:5px;margin-right:auto}' +
    '.ht-dots i{width:7px;height:7px;border-radius:50%;background:#d8d4cb}.ht-dots i.on{background:#00C9A7;width:18px;border-radius:4px}' +
    '.ht-b{font:700 .92rem/1 "DM Sans",sans-serif;border-radius:999px;padding:10px 16px;cursor:pointer;border:1.5px solid #0f0f23;background:#fff;color:#0f0f23}' +
    '.ht-b.go{background:#0f0f23;color:#fff}.ht-b.go:hover{background:#00C9A7;border-color:#00C9A7;color:#0f0f23}' +
    '.ht-mouth{transform-origin:32px 41px;transform-box:view-box}.talk .ht-mouth{animation:htTalk .32s ease-in-out infinite alternate}' +
    '@keyframes htTalk{from{transform:scaleY(1)}to{transform:scaleY(2.1) translateY(.6px)}}' +
    '.ht-snd{position:absolute;top:10px;right:48px;height:32px;border-radius:999px;border:0;background:#f3f1ec;color:#0f0f23;font:700 .78rem/1 "DM Sans",sans-serif;width:32px;padding:0;display:flex;align-items:center;justify-content:center;cursor:pointer}' +
    '.ht-snd svg{width:17px;height:17px}.ht-snd[aria-pressed="false"]{color:#6b7280}' +
    '.ht-box .ht-hd{margin-right:76px}' +
    '.ht-x{position:absolute;top:10px;right:10px;width:32px;height:32px;border-radius:50%;border:0;background:#f3f1ec;color:#0f0f23;font-size:1.2rem;line-height:1;cursor:pointer}' +
    '@media (max-width:700px){.ht-box{left:12px!important;right:12px;width:auto;top:auto!important;bottom:calc(12px + env(safe-area-inset-bottom,0px))}}' +
    '@media (prefers-reduced-motion:reduce){.ht-spot,.ht-box{transition:none}.ht-spot:after,.ht-face,.ht-eyes,.talk .ht-mouth{animation:none}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  btn.insertAdjacentHTML('afterbegin', FACE);

  function track(step) { try { if (window.gtag) gtag('event', 'home_tour', { step: String(step) }); } catch (e) {} }

  var i = -1, ov, spot, box, raf, prevFocus, timer, open = false;
  var AUDIO_V = 'k1';  /* bump when the recordings change (tools/packy_voice.py) */
  var au = new Audio(); au.preload = 'none';
  var voice = true; try { voice = localStorage.getItem('psTourVoice') !== 'off'; } catch (e) {}
  var SND_ON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>';
  var SND_OFF = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l5 6M22 9l-5 6"/></svg>';

  function talking(on) { var f = box && box.querySelector('.ht-face'); if (f) f.classList.toggle('talk', !!on); }
  function hush() { clearTimeout(timer); try { au.pause(); } catch (e) {} talking(false); }
  function speak() {
    hush(); if (!voice) return;
    var k = i;
    au.src = '/audio/packy-tour-' + (k + 1) + '.mp3?v=' + AUDIO_V;
    au.onplaying = function () { if (open && k === i) talking(true); };
    au.onended = function () {
      talking(false);
      if (open && k === i && voice && !STEPS[k].last) timer = setTimeout(function () { if (open && k === i) show(i + 1); }, 1300);
    };
    au.onerror = function () { talking(false); };
    var pr = au.play(); if (pr && pr.catch) pr.catch(function () { talking(false); });
  }
  function sndBtn() {
    return '<button type="button" class="ht-snd" aria-pressed="' + voice + '" aria-label="Packy\u2019s voice" title="' + (voice ? 'Voice on' : 'Voice off') + '">' +
      (voice ? SND_ON : SND_OFF) + '</button>';
  }
  var phone = function () { return window.innerWidth <= 700; };

  function target() { return document.querySelector(STEPS[i].el); }

  function place() {
    var el = target(); if (!el) return;
    var s = STEPS[i], r = el.getBoundingClientRect(), p = s.pad;
    var top = r.top - p, h = r.height + 2 * p;
    var room = window.innerHeight - (phone() ? box.offsetHeight + 24 : 0);
    if (s.el === '#plan') { h = Math.min(h, Math.max(160, room - Math.max(top, 84) - 8)); }
    spot.style.top = top + 'px'; spot.style.left = (r.left - p) + 'px';
    spot.style.width = (r.width + 2 * p) + 'px'; spot.style.height = h + 'px';
    spot.style.borderRadius = getComputedStyle(el).borderRadius === '0px' ? '14px' : '';
    if (phone()) return;
    var bw = box.offsetWidth, bh = box.offsetHeight, vw = window.innerWidth, vh = window.innerHeight;
    var bt = top + h + 14, bl = Math.min(Math.max(12, r.left - p), vw - bw - 12);
    if (bt + bh > vh - 12) bt = top - bh - 14;
    if (bt < 84) { bt = Math.min(vh - bh - 24, Math.max(84, top + 24)); bl = Math.min(vw - bw - 24, r.right - bw - 24); }
    box.style.top = bt + 'px'; box.style.left = Math.max(12, bl) + 'px';
  }
  function loop() { place(); raf = requestAnimationFrame(loop); }

  function render() {
    var s = STEPS[i], n = STEPS.length;
    box.innerHTML = sndBtn() + '<button type="button" class="ht-x" aria-label="Close the tour">\u00d7</button>' +
      '<div class="ht-hd"><div class="ht-face">' + FACE + '</div><div><p class="ht-t" id="htT">' + s.t + '</p>' +
      '<p class="ht-n">Step ' + (i + 1) + ' of ' + n + '</p></div></div>' +
      '<p class="ht-d" id="htD">' + s.d + '</p>' +
      '<div class="ht-ft"><span class="ht-dots" aria-hidden="true">' +
      STEPS.map(function (_, k) { return '<i' + (k === i ? ' class="on"' : '') + '></i>'; }).join('') + '</span>' +
      (i > 0 ? '<button type="button" class="ht-b" data-a="back">Back</button>' : '') +
      (s.last ? '<button type="button" class="ht-b go" data-a="plan">Start my plan \u2192</button>'
              : '<button type="button" class="ht-b go" data-a="next">Next \u2192</button>') + '</div>';
    var go = box.querySelector('.go'); if (go) go.focus({ preventScroll: true });
  }

  function show(k) {
    i = k; render(); track(i + 1); speak();
    var el = target(); if (!el) return;
    var row = el.parentElement;  /* the chip row scrolls sideways on phones: bring the chip into it */
    if (row && row.scrollWidth > row.clientWidth + 2) row.scrollLeft = Math.max(0, el.offsetLeft - row.offsetLeft - 16);
    var r = el.getBoundingClientRect();
    var y = window.scrollY + r.top - (phone() ? 90 : Math.max(90, (window.innerHeight - r.height) / 2 - 60));
    if (STEPS[i].el === '#plan') y = window.scrollY + r.top - 90;
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: Math.max(0, y), behavior: reduce ? 'auto' : 'smooth' });
  }

  function close(how) {
    open = false; hush(); cancelAnimationFrame(raf);
    [ov, spot, box].forEach(function (e) { if (e && e.parentNode) e.parentNode.removeChild(e); });
    document.removeEventListener('keydown', key);
    track(how);
    if (how !== 'plan' && prevFocus) prevFocus.focus({ preventScroll: true });
  }

  function key(e) {
    if (e.key === 'Escape') close('close');
    else if (e.key === 'ArrowRight' && !STEPS[i].last) show(i + 1);
    else if (e.key === 'ArrowLeft' && i > 0) show(i - 1);
  }

  function start() {
    prevFocus = document.activeElement;
    ov = document.createElement('div'); ov.className = 'ht-ov';
    spot = document.createElement('div'); spot.className = 'ht-spot';
    box = document.createElement('div'); box.className = 'ht-box';
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-labelledby', 'htT'); box.setAttribute('aria-describedby', 'htD');
    document.body.appendChild(ov); document.body.appendChild(spot); document.body.appendChild(box);
    box.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.classList.contains('ht-x')) return close('close');
      if (b.classList.contains('ht-snd')) {
        voice = !voice; try { localStorage.setItem('psTourVoice', voice ? 'on' : 'off'); } catch (e) {}
        b.outerHTML = sndBtn(); track(voice ? 'voice_on' : 'voice_off');
        if (voice) speak(); else hush();
        return;
      }
      var a = b.getAttribute('data-a');
      if (a === 'next') show(i + 1);
      else if (a === 'back') show(i - 1);
      else if (a === 'plan') {
        track('finish'); close('plan');
        var d = document.getElementById('destination');
        var p = document.getElementById('plan');
        if (p) p.scrollIntoView({ behavior: 'smooth', block: 'start' });
        if (d) setTimeout(function () { d.focus({ preventScroll: true }); }, 600);
      }
    });
    document.addEventListener('keydown', key);
    open = true; track('start'); show(0); loop();
  }

  btn.addEventListener('click', start);
})();
