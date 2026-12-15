// Rio & Yui drawn with the exact 夏見 drawing style (same palette, line, eyes, hair technique).
'use strict';
const N = require('./nlib.js');
const { ell, circ, poly, rrect, css, mix, clamp, lerp, G } = N;

const PAL = {
  yui: Object.assign({}, G),
  rio: Object.assign({}, G, {
    hair: '#2A2430', hairS: '#1C1722', hairHi: '#585068', iris: '#4E6A8E', eye: '#2C2838',
    jacket: '#272645', jacketS: '#1B1A33', jacketHi: '#3A3960', button: '#E2B54C', pants: '#272645', pantsS: '#1B1A33', shirt: '#FBF8F1',
  }),
};
PAL.milo = Object.assign({}, G, {
  hair: '#24222C', hairS: '#16151C', hairHi: '#4C4858', iris: '#5A4038', eye: '#2A2430',
  blouse: '#FFFFFF', blouseS: '#E2E4EE', skirt: '#5B7FB4', skirtS: '#46679A', sock: '#FFFFFF', shoe: '#F2F2F4', frame: '#6B4A3A',
});
PAL.rio = Object.assign({}, PAL.rio, {
  hair: '#2A2430', hairS: '#1C1722', hairHi: '#585068', iris: '#4E6A8E', eye: '#2C2838',   // same Rio as rio-story-02 (blue hoodie)
  jacket: '#5B8FD0', jacketS: '#4672AE', jacketHi: '#8DB6E6', pants: '#36405E', pantsS: '#283049', shoe: '#F2EEE6',
});
function isGirl(w) { return w === 'yui' || w === 'milo'; }
function isBoy(w) { return w === 'rio'; }
function pc(p, name, sh) { return sh ? mix(p[name], '#3A3058', sh) : p[name]; }
const LW = 2.6;

// thick outlined limb along a quadratic (a -> ctrl -> b)
function limb(c, p, a, ctrl, b, w, col) {
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.lineWidth = w + LW * 2; c.strokeStyle = p.line; c.beginPath(); c.moveTo(a[0], a[1]); c.quadraticCurveTo(ctrl[0], ctrl[1], b[0], b[1]); c.stroke();
  c.lineWidth = w; c.strokeStyle = col; c.beginPath(); c.moveTo(a[0], a[1]); c.quadraticCurveTo(ctrl[0], ctrl[1], b[0], b[1]); c.stroke();
}
function seg2(c, p, pts, w, col) { // outlined polyline
  c.lineCap = 'round'; c.lineJoin = 'round';
  for (const [ww, cc] of [[w + LW * 2, p.line], [w, col]]) { c.lineWidth = ww; c.strokeStyle = cc; c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); c.stroke(); }
}

// ---------------- head (front), coordinates as in drawGirlSeated ----------------
function drawBackHair(c, who, st) {
  const p = PAL[who], sh = st.shade || 0, sway = st.sway || 0;
  c.fillStyle = pc(p, 'hair', sh); c.strokeStyle = p.line; c.lineWidth = LW;
  if (who === 'milo') { // head-hugging back hair + high ponytail (swings with st.sway / st.pony)
    const pw = (st.pony || 0) + sway * 4;
    c.beginPath(); c.moveTo(48, -318); c.bezierCurveTo(96 + pw * 0.4, -330, 112 + pw, -262, 92 + pw * 1.6, -196); c.quadraticCurveTo(84 + pw * 1.4, -226, 70 + pw * 0.6, -238); c.quadraticCurveTo(76 + pw * 0.8, -260, 44, -296); c.closePath(); c.fill(); c.stroke();
    c.strokeStyle = pc(p, 'hairHi', sh); c.lineWidth = 3; c.beginPath(); c.moveTo(70, -312); c.quadraticCurveTo(96 + pw * 0.5, -296, 96 + pw, -240); c.stroke();
    c.fillStyle = '#D9516A'; c.strokeStyle = p.line; c.lineWidth = LW; ell(c, 52, -310, 7, 9, 0.6); c.fill(); c.stroke();   // hair tie
    c.fillStyle = pc(p, 'hair', sh);
    c.beginPath(); c.moveTo(0, -330); c.bezierCurveTo(-70, -326, -74, -262, -66, -214); c.lineTo(66, -214); c.bezierCurveTo(74, -262, 70, -326, 0, -330); c.fill(); c.stroke();
  } else if (isGirl(who)) {
    c.beginPath(); c.moveTo(0, -318);
    c.bezierCurveTo(-76, -312, -80, -250, -76, -206); c.quadraticCurveTo(-74, -186, -60 + sway * 3, -178); c.lineTo(60 + sway * 3, -178); c.quadraticCurveTo(74, -186, 76, -206); c.bezierCurveTo(80, -250, 76, -312, 0, -318); c.fill(); c.stroke();
  } else {
    c.beginPath(); c.moveTo(0, -326);
    c.bezierCurveTo(-74, -322, -76, -266, -66, -226); c.quadraticCurveTo(-60, -212, -50, -214); c.lineTo(50, -214); c.quadraticCurveTo(60, -212, 66, -226); c.bezierCurveTo(76, -266, 74, -322, 0, -326); c.fill(); c.stroke();
  }
}
function drawFace(c, who, st) {
  const p = PAL[who], sh = st.shade || 0, lk = (st.look || 0) * 7, sway = st.sway || 0;
  c.strokeStyle = p.line; c.lineWidth = LW; c.lineJoin = 'round'; c.lineCap = 'round';
  // ears (Rio only, hair is short)
  if (isBoy(who)) { c.fillStyle = pc(p, 'skin', sh); for (const sx of [-1, 1]) { ell(c, sx * 55 + lk * 0.2, -232, 9, 14); c.fill(); c.stroke(); } }
  // face
  c.fillStyle = pc(p, 'skin', sh); c.beginPath(); c.moveTo(-54, -268);
  if (isBoy(who)) { c.bezierCurveTo(-56, -220, -40, -198, 0 + lk * 0.3, -186); c.bezierCurveTo(40, -198, 56, -220, 54, -268); }
  else { c.bezierCurveTo(-56, -222, -42, -198, 0 + lk * 0.3, -184); c.bezierCurveTo(42, -198, 56, -222, 54, -268); }
  c.quadraticCurveTo(0, -300, -54, -268); c.fill(); c.stroke();
  // blush
  const ba = isGirl(who) ? 0.5 : 0.28 + (st.blush || 0) * 0.3;
  c.fillStyle = css(p.blush, ba + (isGirl(who) ? (st.blush || 0) * 0.3 : 0)); ell(c, -32 + lk, -212, 11, 5.5); c.fill(); ell(c, 32 + lk, -212, 11, 5.5); c.fill();
  if (isGirl(who) || st.blush) { c.strokeStyle = css('#E9776C', isGirl(who) ? 0.7 : 0.5); c.lineWidth = 1.5; for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) { const bx = sx * 32 + lk - 6 + i * 5; c.beginPath(); c.moveTo(bx, -209); c.lineTo(bx + 3, -215); c.stroke(); } }
  // eyes
  const bl = clamp(st.blink || 0); const eyeH = isBoy(who) ? 12.5 : 14; const wide = st.wide ? 1.12 : 1;
  const mood = st.mood || 'normal';
  for (const sx of [-1, 1]) {
    const ex = sx * 22 + lk, ey = -229;
    if (mood === 'happy') { // ^ ^ closed smile eyes
      c.strokeStyle = p.eye; c.lineWidth = 3.6; c.beginPath(); c.moveTo(ex - 12, ey + 3); c.quadraticCurveTo(ex, ey - 10, ex + 12, ey + 3); c.stroke(); continue;
    }
    if (bl > 0.85) { c.strokeStyle = p.eye; c.lineWidth = 3.2; c.beginPath(); c.moveTo(ex - 12, ey - 1); c.quadraticCurveTo(ex, ey + 6, ex + 12, ey - 1); c.stroke(); continue; }
    const ry = eyeH * wide * (1 - bl);
    c.save(); ell(c, ex, ey, 11 * (wide > 1 ? 1.06 : 1), ry); c.clip();
    c.fillStyle = p.eye; c.fillRect(ex - 12, ey - 16, 24, 32);
    const px = (st.gaze || 0) * 3;
    c.fillStyle = p.iris; ell(c, ex + lk * 0.15 + px, ey + 6, 9, 8); c.fill();
    c.fillStyle = '#1E1426'; ell(c, ex + lk * 0.15 + px, ey + 1, st.wide ? 3.6 : 4.5, st.wide ? 5 : 6); c.fill();
    c.fillStyle = '#FFFFFF'; circ(c, ex + 4 + lk * 0.1 + px, ey - 6, 4.2); c.fill(); circ(c, ex - 4 + px, ey + 7, 2); c.fill();
    c.restore();
    c.strokeStyle = p.eye; c.lineWidth = 3.6;
    // lid: worried = inner end raised ; angry = inner end lowered
    let inner = 0; if (mood === 'worried' || mood === 'sad') inner = -4; if (mood === 'annoyed') inner = 3;
    const xi = ex - sx * 13, xo = ex + sx * 13;
    c.beginPath(); c.moveTo(xi, ey - ry + 2 + inner); c.quadraticCurveTo(ex, ey - ry - 4 + inner * 0.4, xo, ey - ry + 1); c.stroke();
    if (isGirl(who)) { c.lineWidth = 2; c.beginPath(); c.moveTo(ex + sx * 11, ey - ry + 2); c.lineTo(ex + sx * 15, ey - ry); c.stroke(); }
    if (mood === 'annoyed') { c.lineWidth = 2.4; c.beginPath(); c.moveTo(ex - 11, ey + ry * 0.35); c.lineTo(ex + 11, ey + ry * 0.35); c.stroke(); }
  }
  // brows peeking under bangs (only for strong moods)
  if (mood === 'worried' || mood === 'sad' || mood === 'annoyed' || mood === 'surprised') {
    c.strokeStyle = pc(p, 'hairS', sh); c.lineWidth = 3.2;
    for (const sx of [-1, 1]) { const ex = sx * 22 + lk; const d = mood === 'annoyed' ? 5 : mood === 'surprised' ? -3 : -6;
      c.beginPath(); c.moveTo(ex - sx * 12, -250 + d); c.lineTo(ex + sx * 9, -252 - d * 0.3); c.stroke(); }
  }
  // nose + mouth
  c.strokeStyle = '#D99C88'; c.lineWidth = 2; c.beginPath(); c.moveTo(lk * 1.1 + 1, -217); c.lineTo(lk * 1.1 + 3, -214); c.stroke();
  const talk = clamp(st.talk || 0), mouth = st.mouth || 'smile';
  const mx = lk;
  if (talk > 0.08 || mouth === 'open' || mouth === 'o') {
    const ow = mouth === 'o' ? 5 + talk * 2 : 6 + talk * 4, oh = mouth === 'o' ? 5 + talk * 3 : 2.5 + talk * 7.5;
    c.fillStyle = '#7A2E36'; c.strokeStyle = '#8E3A3A'; c.lineWidth = 2;
    c.beginPath(); c.moveTo(mx - ow, -202); c.quadraticCurveTo(mx, -202 - 2, mx + ow, -202); c.quadraticCurveTo(mx + ow * 0.9, -202 + oh * 1.6, mx, -202 + oh * 1.7); c.quadraticCurveTo(mx - ow * 0.9, -202 + oh * 1.6, mx - ow, -202); c.closePath(); c.fill(); c.stroke();
    if (oh > 5) { c.fillStyle = '#E8837C'; ell(c, mx, -202 + oh * 1.3, ow * 0.55, oh * 0.35); c.fill(); }
  } else if (mouth === 'flat') {
    c.strokeStyle = '#B5564F'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(-5 + mx, -200); c.lineTo(5 + mx, -200); c.stroke();
  } else if (mouth === 'frown') {
    c.strokeStyle = '#B5564F'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(-6 + mx, -198); c.quadraticCurveTo(mx, -203, 6 + mx, -198); c.stroke();
  } else if (mouth === 'grin') {
    c.fillStyle = '#7A2E36'; c.strokeStyle = '#8E3A3A'; c.lineWidth = 2;
    c.beginPath(); c.moveTo(mx - 9, -203); c.quadraticCurveTo(mx, -200, mx + 9, -203); c.quadraticCurveTo(mx, -190, mx - 9, -203); c.closePath(); c.fill(); c.stroke();
  } else {
    c.strokeStyle = '#B5564F'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(-5 + mx, -201); c.quadraticCurveTo(mx, -198, 5 + mx, -201); c.stroke();
  }
  // sweat drop
  if (st.sweat) { const k = st.sweat; c.fillStyle = css('#BFE3F6', 0.95); c.strokeStyle = css('#5E9CC4', 0.9); c.lineWidth = 2;
    const sx = 62, sy = -262 + (k % 1) * 6; c.beginPath(); c.moveTo(sx, sy - 14); c.quadraticCurveTo(sx + 9, sy, sx, sy + 5); c.quadraticCurveTo(sx - 9, sy, sx, sy - 14); c.fill(); c.stroke(); }
  // glasses (milo): round thin frames
  if (who === 'milo') {
    c.strokeStyle = p.frame; c.lineWidth = 2.6;
    for (const sx of [-1, 1]) { circ(c, sx * 22 + lk, -228, 17); c.stroke(); }
    c.beginPath(); c.moveTo(-5 + lk, -230); c.quadraticCurveTo(lk, -234, 5 + lk, -230); c.stroke();
    for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 39 + lk, -232); c.lineTo(sx * 52, -236); c.stroke(); }
    c.strokeStyle = 'rgba(255,255,255,0.7)'; c.lineWidth = 2.2;
    for (const sx of [-1, 1]) { c.beginPath(); c.arc(sx * 22 + lk, -228, 12.5, -2.5, -1.9); c.stroke(); }
  }
  // hair: side locks + bangs
  c.fillStyle = pc(p, 'hair', sh); c.strokeStyle = p.line; c.lineWidth = LW;
  if (isGirl(who)) {
    const lockY = who === 'milo' ? -206 : -190;
    for (const sx of [-1, 1]) { const tip = sway * 2.5 * sx; c.beginPath(); c.moveTo(sx * 60, -276); c.quadraticCurveTo(sx * 64, -230, sx * 54 + tip, lockY); c.quadraticCurveTo(sx * 46, -214, sx * 44, -262); c.closePath(); c.fill(); c.stroke(); }
    c.beginPath(); c.moveTo(-62, -262); c.bezierCurveTo(-66, -312, -30, -330, 0, -330); c.bezierCurveTo(30, -330, 66, -312, 62, -262);
    const pts = who === 'milo' ? [[50, -256], [42, -249], [30, -251], [24, -246], [12, -249], [0, -247], [-12, -249], [-24, -246], [-30, -251], [-42, -249], [-50, -256]]   // blunt bangs
      : [[48, -262], [38, -252], [30, -266], [18, -248], [8, -264], [0, -246], [-10, -264], [-20, -250], [-30, -266], [-40, -252], [-50, -262]];
    for (const [px, py] of pts) c.lineTo(px + lk * 0.4, py); c.closePath(); c.fill(); c.stroke();
    c.strokeStyle = pc(p, 'hairHi', sh); c.lineWidth = 5; c.beginPath(); c.arc(lk * 0.3, -258, 52, -2.55, -2.05); c.stroke(); c.beginPath(); c.arc(lk * 0.3, -258, 52, -1.75, -1.45); c.stroke(); c.beginPath(); c.arc(lk * 0.3, -258, 52, -1.15, -0.75); c.stroke();
  } else {
    // short side hair above the ears
    for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 62, -280); c.quadraticCurveTo(sx * 64, -248, sx * 58, -236); c.lineTo(sx * 50, -246); c.quadraticCurveTo(sx * 48, -262, sx * 46, -270); c.closePath(); c.fill(); c.stroke(); }
    // soft rounded fringe (same as rio-story-02)
    const left = [-64, -256], right = [64, -256], topY = -334;
    const valleys = [[44, -266], [24, -264], [2, -262], [-20, -264], [-42, -266], [-62, -258]], tips = [[57, -254], [34, -252], [13, -250], [-9, -250], [-31, -252], [-54, -254]];
    c.beginPath(); c.moveTo(left[0], left[1]);
    c.bezierCurveTo(left[0] - 6, topY + 30, -30, topY, 0, topY); c.bezierCurveTo(30, topY, right[0] + 6, topY + 30, right[0], right[1]);
    for (let i = 0; i < tips.length; i++) { const t = tips[i], v = valleys[i];
      c.quadraticCurveTo(t[0] + lk * 0.4 + 6, t[1] - 2, t[0] + lk * 0.4, t[1]); c.quadraticCurveTo(v[0] + lk * 0.4 + 4, v[1] + 4, v[0] + lk * 0.4, v[1]); }
    c.closePath(); c.fill(); c.stroke();
    c.strokeStyle = pc(p, 'hairHi', sh); c.lineWidth = 5; c.beginPath(); c.arc(lk * 0.3, -262, 54, -2.5, -2.05); c.stroke(); c.beginPath(); c.arc(lk * 0.3, -262, 54, -1.7, -1.35); c.stroke();
  }
}

// ---------------- back of head ----------------
function drawHeadBack(c, who, st) {
  const p = PAL[who], sh = st.shade || 0, hs = st.sway || 0;
  c.fillStyle = pc(p, 'skin', sh); c.strokeStyle = p.line; c.lineWidth = LW;
  if (isBoy(who)) { for (const sx of [-1, 1]) { ell(c, sx * 56, -236, 9, 14); c.fill(); c.stroke(); } }
  c.fillStyle = pc(p, 'hair', sh);
  if (isGirl(who)) {
    c.beginPath(); c.moveTo(0, -332); c.bezierCurveTo(-74, -330, -80, -262, -74, -206); c.quadraticCurveTo(-64, -190 + hs * 3, -44, -196); c.quadraticCurveTo(-22, -186 - hs * 3, 0, -194); c.quadraticCurveTo(22, -186 + hs * 3, 44, -196); c.quadraticCurveTo(64, -190 - hs * 3, 74, -206); c.bezierCurveTo(80, -262, 74, -330, 0, -332); c.fill(); c.stroke();
    c.strokeStyle = pc(p, 'hairHi', sh); c.lineWidth = 5; c.beginPath(); c.arc(0, -262, 56, -2.6, -1.95); c.stroke(); c.beginPath(); c.arc(0, -262, 56, -1.55, -1.15); c.stroke();
  } else {
    c.beginPath(); c.moveTo(0, -336); c.bezierCurveTo(-72, -334, -76, -270, -62, -228); c.lineTo(-48, -214); c.lineTo(-30, -222); c.lineTo(-14, -208); c.lineTo(0, -218); c.lineTo(14, -208); c.lineTo(30, -222); c.lineTo(48, -214); c.lineTo(62, -228); c.bezierCurveTo(76, -270, 72, -334, 0, -336); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(-6, -334); c.quadraticCurveTo(4, -362, 22, -356); c.quadraticCurveTo(10, -350, 8, -334); c.closePath(); c.fill(); c.stroke();
    c.strokeStyle = pc(p, 'hairHi', sh); c.lineWidth = 5; c.beginPath(); c.arc(0, -266, 56, -2.6, -1.95); c.stroke(); c.beginPath(); c.arc(0, -266, 56, -1.55, -1.15); c.stroke();
  }
}

// ---------------- torso ----------------
function drawTorso(c, who, st, back) {
  const p = PAL[who], sh = st.shade || 0;
  c.strokeStyle = p.line; c.lineWidth = LW;
  if (isGirl(who)) {
    c.fillStyle = pc(p, 'blouse', sh); c.beginPath(); c.moveTo(-50, -172); c.lineTo(50, -172); c.lineTo(41, -74); c.lineTo(-41, -74); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = pc(p, 'blouseS', sh); poly(c, [22, -150, 50, -172, 41, -74, 26, -74]); c.fill();
    for (const sx of [-1, 1]) { c.fillStyle = pc(p, sx > 0 ? 'blouseS' : 'blouse', sh); c.beginPath(); c.moveTo(sx * 44, -172); c.quadraticCurveTo(sx * 68, -168, sx * 70, -122); c.lineTo(sx * 50, -118); c.lineTo(sx * 44, -150); c.closePath(); c.fill(); c.stroke(); }
    if (back) {
      c.fillStyle = pc(p, 'collar', sh); c.beginPath(); c.moveTo(-52, -176); c.lineTo(52, -176); c.lineTo(46, -118); c.lineTo(-46, -118); c.closePath(); c.fill(); c.stroke();
      c.strokeStyle = G.blouse; c.lineWidth = 2.4; for (const ins of [7, 13]) { c.beginPath(); c.moveTo(-52 + ins, -176); c.lineTo(-46 + ins, -118 + 0); c.lineTo(46 - ins, -118); c.lineTo(52 - ins, -176); c.stroke(); }
      c.strokeStyle = p.line; c.lineWidth = LW;
      return;
    }
    if (who === 'milo') { // plain white tee: round neckline, short sleeves, a soft fold line
      c.fillStyle = pc(p, 'skin', sh); c.beginPath(); c.moveTo(-17, -173); c.quadraticCurveTo(0, -156, 17, -173); c.closePath(); c.fill(); c.stroke();
      c.strokeStyle = css(p.line, 0.35); c.lineWidth = 2; c.beginPath(); c.moveTo(-30, -128); c.quadraticCurveTo(-8, -120, 2, -126); c.stroke();
      c.beginPath(); c.moveTo(-34, -88); c.quadraticCurveTo(0, -82, 30, -90); c.stroke();
      c.strokeStyle = p.line; c.lineWidth = LW; return;
    }
    c.fillStyle = pc(p, 'blouse', sh); poly(c, [-20, -176, 20, -176, 0, -124]); c.fill();
    c.fillStyle = pc(p, 'collar', sh);
    for (const sx of [-1, 1]) { poly(c, [sx * 52, -170, sx * 20, -178, 0, -122, sx * 16, -112, sx * 46, -150]); c.fill(); c.stroke(); }
    c.strokeStyle = G.blouse; c.lineWidth = 2.4; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 46, -160); c.lineTo(sx * 13, -116); c.stroke(); }
    c.strokeStyle = p.line; c.lineWidth = LW;
  } else {
    // gakuran jacket
    c.fillStyle = pc(p, 'jacket', sh); c.beginPath(); c.moveTo(-54, -172); c.lineTo(54, -172); c.lineTo(48, -44); c.lineTo(-48, -44); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = pc(p, 'jacketS', sh); poly(c, [24, -150, 54, -172, 48, -44, 28, -44]); c.fill();
    for (const sx of [-1, 1]) { c.fillStyle = pc(p, sx > 0 ? 'jacketS' : 'jacket', sh); c.beginPath(); c.moveTo(sx * 46, -174); c.quadraticCurveTo(sx * 72, -170, sx * 74, -120); c.lineTo(sx * 52, -116); c.lineTo(sx * 46, -150); c.closePath(); c.fill(); c.stroke(); }
    if (!back) {
      // hoodie: hood rolled round the neck, drawstrings, kangaroo pocket, ribbed hem
      c.strokeStyle = p.line; c.lineWidth = LW;
      c.fillStyle = pc(p, 'jacketS', sh); c.beginPath(); c.moveTo(-40, -178); c.quadraticCurveTo(-46, -150, -16, -146); c.quadraticCurveTo(0, -150, 16, -146); c.quadraticCurveTo(46, -150, 40, -178); c.quadraticCurveTo(0, -196, -40, -178); c.closePath(); c.fill(); c.stroke();
      c.fillStyle = pc(p, 'jacketHi', sh); c.beginPath(); c.moveTo(-22, -176); c.quadraticCurveTo(0, -160, 22, -176); c.quadraticCurveTo(0, -184, -22, -176); c.fill();
      c.strokeStyle = '#F4F4F6'; c.lineWidth = 3; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 9, -152); c.quadraticCurveTo(sx * 11, -130, sx * 8 + sx * 2, -116); c.stroke(); }
      c.fillStyle = '#F4F4F6'; for (const sx of [-1, 1]) { circ(c, sx * 10, -114, 2.6); c.fill(); }
      c.strokeStyle = css(p.line, 0.55); c.lineWidth = 2; c.beginPath(); c.moveTo(-32, -92); c.lineTo(32, -92); c.lineTo(38, -56); c.lineTo(-38, -56); c.closePath(); c.stroke();
      c.fillStyle = pc(p, 'jacketS', sh); c.strokeStyle = p.line; c.lineWidth = LW; c.beginPath(); c.moveTo(-48, -56); c.lineTo(48, -56); c.lineTo(48, -44); c.lineTo(-48, -44); c.closePath(); c.fill(); c.stroke();
    } else {
      c.strokeStyle = p.line; c.lineWidth = LW; c.fillStyle = pc(p, 'jacket', sh); rrect(c, -20, -192, 40, 20, 5); c.fill(); c.stroke();
      c.strokeStyle = pc(p, 'jacketS', sh); c.lineWidth = 2.5; c.beginPath(); c.moveTo(0, -168); c.lineTo(0, -46); c.stroke();
    }
    c.strokeStyle = p.line; c.lineWidth = LW;
  }
}

function drawNeck(c, who, st) {
  const p = PAL[who], sh = st.shade || 0;
  c.fillStyle = pc(p, 'skin', sh); c.strokeStyle = p.line; c.lineWidth = LW;
  c.fillRect(-11, -198, 22, 26); c.beginPath(); c.moveTo(-11, -198); c.lineTo(-11, -176); c.moveTo(11, -198); c.lineTo(11, -176); c.stroke();
  c.fillStyle = pc(p, 'skinS', sh); poly(c, [-11, -196, 11, -196, 11, -186, -11, -182]); c.fill();
}
function drawRibbon(c, who, st) {
  const p = PAL[who], sh = st.shade || 0; if (who !== 'yui') return;
  c.strokeStyle = p.line; c.lineWidth = LW; c.fillStyle = pc(p, 'ribbon', sh);
  poly(c, [0, -122, -26, -136, -30, -110]); c.fill(); c.stroke(); poly(c, [0, -122, 26, -136, 30, -110]); c.fill(); c.stroke();
  const fl = Math.sin((st.time || 0) * 2.1) * 3 + (st.flutter || 0);
  poly(c, [-4, -120, -14 + fl, -86, -4 + fl, -90, 0, -118]); c.fill(); c.stroke(); poly(c, [4, -120, 14 + fl, -88, 6 + fl, -92, 0, -118]); c.fill(); c.stroke();
  c.fillStyle = pc(p, 'ribbonS', sh); ell(c, 0, -122, 7, 7); c.fill(); c.stroke();
}


// ---------------- hands with fingers ----------------
// local frame: wrist at (0,0), fingers point to +y (direction elbow -> hand). m = +1 right arm, -1 left arm (thumb side).
// every part is a capsule (a->b, width w) or the palm; all outlines are drawn first, then all fills, so the hand reads as one shape.
const HANDS = {
  // [palm w, palm h], fingers: [x, y, angle, length, curl], thumb: [x, y, angle, length]
  relax:  { palm: [10, 9],  f: [[-5.4, 13, 0.10, 8, 0.5], [-1.8, 14, 0.03, 9.5, 0.45], [1.8, 14, -0.03, 9, 0.45], [5.2, 12.5, -0.10, 7, 0.5]], t: [-9, 6, 0.75, 8] },
  open:   { palm: [10.5, 9], f: [[-6.5, 12, 0.36, 12.5, 0], [-2.2, 14, 0.12, 15, 0], [2.2, 14, -0.12, 14.5, 0], [6.4, 12, -0.36, 11.5, 0]], t: [-10, 5, 0.95, 10] },
  fist:   { palm: [11.5, 11], f: [], t: [-8, 9, 0.35, 7], knuckles: true },
  point:  { palm: [10, 11.5], f: [[-5.5, 14, 0.05, 16, 0]], t: [-8.5, 8, 0.35, 6.5], curled: true },
  peace:  { palm: [11, 10.5], f: [[-4.5, 13, 0.18, 15, 0], [0.5, 13.5, -0.14, 15, 0]], t: [-9.5, 7, 0.6, 7], knuckles: true },
  thumb:  { palm: [12.5, 10.5], f: [], t: [-8.5, 9, 0.45, 9.5], tw: 3, rows: true },
  gripFront: { palm: [0, 0], f: [[-9, -2, 1.45, 9, 0.6], [-9, 4, 1.5, 9.5, 0.6], [-9, 10, 1.55, 9, 0.6]], t: [9, 0, -1.3, 8] },
};
function capsule(c, a, b, w) { c.lineWidth = w; c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); }
function fingerPts(fx, fy, ang, len, curl) {
  const a = [fx, fy], d = [Math.sin(-ang), Math.cos(ang)];
  const k = [fx + d[0] * len * 0.55, fy + d[1] * len * 0.55];
  const ang2 = ang - curl * 1.4 * Math.sign(fx || 1) * 0 + 0; // curl bends toward the palm (toward -z): shown as a shorter, bent tip
  const d2 = [Math.sin(-(ang)), Math.cos(ang) * (1 - curl * 0.9)];
  const b = [k[0] + d2[0] * len * 0.45, k[1] + d2[1] * len * 0.45];
  return [a, k, b];
}
function drawHand(c, p, sh, e, h, kind, m) {
  const H = HANDS[kind] || HANDS.relax;
  const dx = h[0] - e[0], dy = h[1] - e[1], rot = Math.atan2(dy, dx) - Math.PI / 2;
  const skin = pc(p, 'skin', sh), FW = 5.4, OL = LW * 0.85;
  c.save(); c.translate(h[0], h[1]); c.rotate(rot); c.scale(m, 1);
  c.lineCap = 'round'; c.lineJoin = 'round';
  const parts = [];
  for (const f of H.f) { const [a, k, b] = fingerPts(f[0], f[1] - 3, f[2], f[3], f[4]); parts.push([[a, k, b], FW]); }
  if (H.t) { const t = H.t, d = [Math.sin(t[2]) * -1, Math.cos(t[2])]; const a = [t[0] * 0.6, t[1] - 2]; const b = [t[0] + d[0] * t[3] * -0.2 + Math.sin(t[2]) * -t[3] * 0.9 * -1, t[1] + d[1] * t[3]];
    parts.push([[a, [t[0], t[1]], [t[0] - Math.sin(t[2]) * t[3], t[1] + Math.cos(t[2]) * t[3]]], FW + 0.6 + (H.tw || 0)]); }
  // outline pass
  c.strokeStyle = p.line;
  for (const [pts, w] of parts) { c.lineWidth = w + OL * 2; c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); c.stroke(); }
  if (H.palm[0]) { c.fillStyle = p.line; ell(c, 0, 5, H.palm[0] + OL, H.palm[1] + OL); c.fill(); }
  // fill pass
  c.strokeStyle = skin;
  for (const [pts, w] of parts) { c.lineWidth = w; c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); c.stroke(); }
  if (H.palm[0]) { c.fillStyle = skin; ell(c, 0, 5, H.palm[0], H.palm[1]); c.fill(); }
  // finger separation lines on the palm edge + knuckles
  c.strokeStyle = css(p.line, 0.55); c.lineWidth = 1.3;
  if (H.rows) { for (const y of [1, 5.5, 10]) { c.beginPath(); c.moveTo(-1, y); c.quadraticCurveTo(6, y + 1.5, 11, y - 1); c.stroke(); } }
  if (H.knuckles) { for (const x of [-5, 0, 5]) { c.beginPath(); c.moveTo(x, 10); c.lineTo(x, 14.5); c.stroke(); } }
  else if (H.curled) { for (const y of [7, 11.5]) { c.beginPath(); c.moveTo(-1, y); c.quadraticCurveTo(4, y + 1.5, 9, y - 0.5); c.stroke(); } }
  else if (H.f.length >= 3) { for (let i = 0; i < H.f.length - 1; i++) { const x = (H.f[i][0] + H.f[i + 1][0]) / 2; c.beginPath(); c.moveTo(x, 9); c.lineTo(x, 13); c.stroke(); } }
  c.restore();
}

// arm: shoulder at sleeve end (sx*60,-122). e = elbow ctrl, h = hand. sleeveCol for rio (long sleeve)
function drawArm(c, who, st, sx, arm) {
  const p = PAL[who], sh = st.shade || 0;
  const s0 = [sx * (isBoy(who) ? 63 : 60), -122];
  if (isBoy(who)) { // long jacket sleeve to the wrist
    const w = [lerp(arm.e[0], arm.h[0], 0.82), lerp(arm.e[1], arm.h[1], 0.82)];
    limb(c, p, s0, arm.e, w, 20, pc(p, sx > 0 ? 'jacketS' : 'jacket', sh));
  } else limb(c, p, s0, arm.e, arm.h, 16, pc(p, 'skin', sh));
  if (arm.phone === undefined) drawHand(c, p, sh, arm.e, arm.h, arm.hand || 'relax', sx);
  if (arm.phone !== undefined) { // phone held at the ear: we see the BACK of the phone, fingers wrap round its outer edge
    const skin = pc(p, 'skin', sh), OL = LW * 0.85, FW = 5.6;
    c.save(); c.translate(arm.h[0], arm.h[1]); c.rotate(arm.phone);
    c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = p.line; c.lineWidth = LW;
    c.fillStyle = skin; ell(c, sx * 5, 4, 11, 12); c.fill(); c.stroke();                     // palm behind the phone
    c.fillStyle = isBoy(who) ? '#C9CDD6' : '#F4B8C8';                                     // phone case
    rrect(c, -9, -34, 18, 42, 5); c.fill(); c.stroke();
    c.fillStyle = '#3A3550'; circ(c, -sx * 3.5, -28, 2.2); c.fill();                         // camera
    c.fillStyle = 'rgba(255,255,255,0.35)'; rrect(c, -sx * 6 - 1, -30, 2.5, 30, 1); c.fill(); // shine
    // fingers: from the outer side (+sx) over the phone toward the face (-sx)
    const F = [[-17, 10, 0.5], [-9.5, 11, 1.5], [-2, 10.5, 2], [5, 8.5, 2.5]];
    const pts = F.map(([y, L, dy]) => [[sx * 12, y + dy], [sx * (12 - L * 0.6), y + dy * 0.4], [sx * (12 - L), y]]);
    const thumb = [[-sx * 6, 12], [-sx * 11, 3], [-sx * 10, -5]];
    for (const pass of [0, 1]) {
      c.strokeStyle = pass ? skin : p.line;
      for (const q of pts.concat([thumb])) { c.lineWidth = (q === thumb ? FW + 0.8 : FW) + (pass ? 0 : OL * 2); c.beginPath(); c.moveTo(q[0][0], q[0][1]); c.quadraticCurveTo(q[1][0], q[1][1], q[2][0], q[2][1]); c.stroke(); }
    }
    c.restore();
  }
  if (arm.phoneHand !== undefined) { // phone held in front, looking at it
    c.save(); c.translate(arm.h[0], arm.h[1] - 8); c.rotate(arm.phoneHand);
    c.fillStyle = '#2E3040'; c.strokeStyle = p.line; c.lineWidth = LW; rrect(c, -14, -26, 28, 44, 6); c.fill(); c.stroke();
    c.fillStyle = '#9CC8EE'; c.fillRect(-10, -22, 20, 34); c.restore();
    drawHand(c, p, sh, arm.e, arm.h, 'gripFront', sx);
  }
}

// ---------------- legs & lower body (local: waist at y=-74, ground at y=GY) ----------------
const GY = 226 - 74 + 74; // feet at y = +152 in upper-body coords (waist -74, so leg room = 226)
const FOOT = 150; // feet y in upper-body coords
function legPts(st, sx) { // returns [hip, knee, foot, lift]
  const mode = st.pose || 'stand';
  const hip = [sx * 18, -36];
  if (mode === 'run' || mode === 'walk') {
    const run = mode === 'run'; const ph = st.phase + (sx > 0 ? Math.PI : 0); const D = st.dir === undefined ? 0.8 : st.dir;
    const s = Math.sin(ph), co = Math.cos(ph);
    const a = (run ? (s > 0 ? 1.05 : 0.7) : 0.4) * s;
    const b = run ? 0.15 + 1.5 * Math.max(0, co) : 0.05 + 0.5 * Math.max(0, co);
    const L1 = 92, L2 = 96;
    const fz = Math.abs(D) < 0.3 ? 0.35 : 1; // toward camera: depth swing shown as small x move
    const knee = [hip[0] + Math.sin(a) * L1 * D * fz, hip[1] + Math.cos(a) * L1];
    const foot = [knee[0] + Math.sin(a - b) * L2 * D * fz, knee[1] + Math.cos(a - b) * L2];
    return [hip, knee, foot, Math.max(0, s)];
  }
  const spread = st.spread || 0;
  return [hip, [sx * (20 + spread * 0.5), 56], [sx * (21 + spread), FOOT], 0];
}
function drawLegs(c, who, st) {
  const p = PAL[who], sh = st.shade || 0;
  const order = st.dir > 0 ? [-1, 1] : [1, -1];
  for (const sx of order) {
    const [hip, knee, foot, lift] = legPts(st, sx);
    if (isGirl(who)) {
      seg2(c, p, [hip, knee, [foot[0], foot[1] - 8]], 22, pc(p, 'skin', sh));
      // socks from mid-shin
      const m = [lerp(knee[0], foot[0], who === 'milo' ? 0.86 : 0.35), lerp(knee[1], foot[1], who === 'milo' ? 0.86 : 0.35)];
      c.lineCap = 'round'; c.strokeStyle = pc(p, 'sock', sh); c.lineWidth = 23; c.beginPath(); c.moveTo(m[0], m[1]); c.lineTo(foot[0], foot[1] - 8); c.stroke();
    } else {
      seg2(c, p, [hip, knee, [foot[0], foot[1] - 8]], 26, pc(p, sx > 0 ? 'pantsS' : 'pants', sh));
    }
    const fs = 1 + lift * 0.18, dx = (st.pose === 'run' || st.pose === 'walk' ? (st.dir === undefined ? 0.8 : st.dir) : 0) * 10;
    c.fillStyle = pc(p, 'shoe', sh); c.strokeStyle = p.line; c.lineWidth = LW; rrect(c, foot[0] - 15 * fs + dx, foot[1] - 12, 30 * fs, 17 * fs, 7); c.fill(); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.25)'; ell(c, foot[0] - 5 + dx, foot[1] - 6, 6 * fs, 2.5); c.fill();
  }
}
function drawSkirt(c, who, st) {
  const p = PAL[who], sh = st.shade || 0; if (!isGirl(who)) return;
  const fl = st.skirtFlare || 0, sw = st.skirtSwing || 0;
  c.strokeStyle = p.line; c.lineWidth = LW;
  if (who === 'milo') { // denim shorts
    c.fillStyle = pc(p, 'skirt', sh);
    c.beginPath(); c.moveTo(-41, -78); c.lineTo(41, -78); c.lineTo(48, -12); c.lineTo(6, -10); c.lineTo(0, -40); c.lineTo(-6, -10); c.lineTo(-48, -12); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = pc(p, 'skirtS', sh); poly(c, [16, -78, 41, -78, 48, -12, 30, -12]); c.globalAlpha = 0.5; c.fill(); c.globalAlpha = 1;
    c.strokeStyle = '#E8C06A'; c.lineWidth = 1.6; c.setLineDash ? 0 : 0;
    c.beginPath(); c.moveTo(-40, -66); c.lineTo(40, -66); c.stroke(); c.beginPath(); c.moveTo(0, -66); c.lineTo(0, -44); c.stroke();
    c.fillStyle = '#E8C06A'; circ(c, 0, -72, 2.6); c.fill();
    c.strokeStyle = 'rgba(255,255,255,0.55)'; c.lineWidth = 2; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 46, -18); c.lineTo(sx * 8, -16); c.stroke(); }
    return;
  }
  c.fillStyle = pc(p, 'skirt', sh); c.beginPath(); c.moveTo(-40, -78); c.lineTo(40, -78); c.lineTo(70 + fl + sw, 30); c.quadraticCurveTo(0 + sw, 38, -70 - fl + sw, 30); c.closePath(); c.fill(); c.stroke();
  c.strokeStyle = pc(p, 'skirtS', sh); c.lineWidth = 2.5; for (const px of [-0.66, -0.33, 0, 0.33, 0.66]) { c.beginPath(); c.moveTo(px * 40, -74); c.lineTo(px * (68 + fl) + sw, 30); c.stroke(); }
  c.fillStyle = pc(p, 'skirtS', sh); poly(c, [12, -78, 40, -78, 70 + fl + sw, 30, 32 + sw, 34]); c.globalAlpha = 0.35; c.fill(); c.globalAlpha = 1;
}
function drawBelt(c, who, st) { return; // rio: jacket hem over pants top
  if (!isBoy(who)) return; const p = PAL.rio, sh = st.shade || 0;
  c.fillStyle = pc(p, 'pants', sh); c.strokeStyle = p.line; c.lineWidth = LW; c.beginPath(); c.moveTo(-44, -70); c.lineTo(44, -70); c.lineTo(46, -20); c.lineTo(-46, -20); c.closePath(); c.fill(); c.stroke();
}

const ARMS = {
  hang: sx => ({ e: [sx * 68, -92], h: [sx * 60, -56] }),
  hips: sx => ({ e: [sx * 96, -96], h: [sx * 48, -70] }),
  wave: sx => ({ e: [sx * 108, -150], h: [sx * 104, -236], rot: 0.3 }),
  ear: sx => ({ e: [sx * 112, -148], h: [sx * 60, -206], phone: sx * 0.32 }),
  look: sx => ({ e: [sx * 78, -60], h: [sx * 20, -112], phoneHand: 0 }),
  chin: sx => ({ e: [sx * 92, -110], h: [sx * 22, -180] }),
  point: sx => ({ e: [sx * 116, -126], h: [sx * 178, -146], rot: 0.5 }),
  head: sx => ({ e: [sx * 98, -214], h: [sx * 48, -296], hand: 'open' }),
  clasp: sx => ({ e: [sx * 64, -70], h: [sx * 10, -46] }),
  fist: sx => ({ e: [sx * 96, -90], h: [sx * 82, -150] }),
};
function armFor(st, sx) {
  const a = sx < 0 ? st.armL : st.armR;
  if (st.pose === 'run' && (a === 'ear' || a === 'point')) return Object.assign({ hand: HAND_OF[a] }, ARMS[a](sx));
  if (st.pose === 'run') { const D = st.dir === undefined ? 0.8 : st.dir; const ph = st.phase + (sx > 0 ? 0 : Math.PI); const s = Math.sin(ph);
    return { hand: (sx < 0 ? st.handL : st.handR) || 'fist', e: [sx * 70 + D * s * -30, -84 + Math.abs(s) * 4], h: [sx * 46 + D * s * 44, -112 - Math.max(0, s) * 26 + Math.max(0, -s) * 14] }; }
  if (st.pose === 'walk') { const ph = st.phase + (sx > 0 ? 0 : Math.PI); const s = Math.sin(ph); return { hand: 'relax', e: [sx * 70 + (st.dir || 0) * s * 10, -86], h: [sx * 62 + (st.dir || 0) * s * 22, -44 - Math.abs(s) * 6] }; }
  const hk = sx < 0 ? st.handL : st.handR;
  let r; if (!a) r = ARMS.hang(sx); else if (typeof a === 'string') r = ARMS[a](sx); else r = a;
  r = Object.assign({ hand: HAND_OF[typeof a === 'string' ? a : 'hang'] || 'relax' }, r); if (hk) r.hand = hk; return r;
}
const HAND_OF = { hang: 'relax', hips: 'fist', wave: 'open', ear: 'relax', look: 'relax', chin: 'relax', point: 'point', clasp: 'relax', fist: 'fist' };
const FRONT_ARMS = new Set(['head', 'ear', 'wave', 'chin', 'look', 'point', 'fist']);

// main: standing character, origin at the feet. s = scale. st.facing flips.
function drawChar(c, x, y, s, who, st) {
  st = Object.assign({}, st || {});
  const mode = st.pose || 'stand';
  if ((mode === 'run' || mode === 'walk') && st.look === undefined) st.look = (st.dir === undefined ? 0.8 : st.dir) * 0.7;
  let bob = 0;
  if (mode === 'run' || mode === 'walk') { const lo = Math.max(legPts(st, -1)[2][1], legPts(st, 1)[2][1]); bob = FOOT - lo - (mode === 'run' ? Math.max(0, Math.sin(st.phase * 2 + 1.2)) * 12 : 0); }
  bob += (st.hop || 0) * -1;
  c.save(); c.translate(x, y); c.scale(s * (st.facing || 1), s);
  c.lineJoin = 'round'; c.lineCap = 'round';
  // ground shadow
  if (st.shadow !== false) { c.fillStyle = 'rgba(30,24,50,0.22)'; ell(c, 0, 2, 62 + bob * 0.4, 11); c.fill(); }
  c.translate(0, -FOOT + bob); // upper coords: waist at y=-74 -> real -226
  const lean = st.lean !== undefined ? st.lean : (mode === 'run' ? 0.12 * (st.dir === undefined ? 0.8 : st.dir) : 0);
  c.rotate(lean);
  const back = !!st.back;
  const L = armFor(st, -1), Rr = armFor(st, 1);
  const tilt = st.tilt || 0;
  if (!back) {
    c.save(); c.translate(0, -190); c.rotate(tilt); c.translate(0, 190); drawBackHair(c, who, st); c.restore();
    if (!FRONT_ARMS.has(st.armL)) drawArm(c, who, st, -1, L);
    if (!FRONT_ARMS.has(st.armR)) drawArm(c, who, st, 1, Rr);
    drawLegs(c, who, st);
    drawBelt(c, who, st);
    drawSkirt(c, who, st);
    drawTorso(c, who, st, false);
    // re-draw hand-on-hip / hanging arms over the torso edge is not needed; ribbon & neck
    drawRibbon(c, who, st);
    drawNeck(c, who, st);
    c.save(); c.translate(0, -190); c.rotate(tilt); c.translate(0, 190); drawFace(c, who, st); c.restore();
    if (FRONT_ARMS.has(st.armL)) drawArm(c, who, st, -1, L);
    if (FRONT_ARMS.has(st.armR)) drawArm(c, who, st, 1, Rr);
  } else {
    drawLegs(c, who, st);
    drawBelt(c, who, st);
    drawSkirt(c, who, st);
    drawNeck(c, who, st);
    drawTorso(c, who, st, true);
    drawArm(c, who, st, -1, L); drawArm(c, who, st, 1, Rr);
    c.save(); c.translate(0, -190); c.rotate(tilt); c.translate(0, 190); drawHeadBack(c, who, st); c.restore();
  }
  c.restore();
}

// head-and-shoulders only (for close-ups), origin = chin-ish (0,-184 in head coords)
function drawBust(c, x, y, s, who, st) {
  st = st || {};
  c.save(); c.translate(x, y); c.scale(s * (st.facing || 1), s); c.lineJoin = 'round'; c.lineCap = 'round';
  const tilt = st.tilt || 0;
  c.save(); c.translate(0, -190); c.rotate(tilt); c.translate(0, 190); drawBackHair(c, who, st); c.restore();
  const L = armFor(st, -1), Rr = armFor(st, 1);
  if (!FRONT_ARMS.has(st.armL)) drawArm(c, who, st, -1, L);
  if (!FRONT_ARMS.has(st.armR)) drawArm(c, who, st, 1, Rr);
  drawBelt(c, who, st); drawSkirt(c, who, st);
  drawTorso(c, who, st, false); drawRibbon(c, who, st); drawNeck(c, who, st);
  c.save(); c.translate(0, -190); c.rotate(tilt); c.translate(0, 190); drawFace(c, who, st); c.restore();
  if (FRONT_ARMS.has(st.armL)) drawArm(c, who, st, -1, L);
  if (FRONT_ARMS.has(st.armR)) drawArm(c, who, st, 1, Rr);
  c.restore();
}

module.exports = { drawChar, drawBust, drawFace, drawBackHair, drawHeadBack, drawTorso, drawArm, PAL, ARMS };
