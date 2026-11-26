/** In-app teaching clips that show the rule moving, e.g. ISA lapse rate falling 2°C / 1000 ft. */
const ConceptVideos = (() => {
  let raf = 0;
  let running = false;
  let onProgress = null;

  function stop() {
    running = false;
    onProgress = null;
    if (raf) window.cancelAnimationFrame(raf);
    raf = 0;
  }

  function size(canvas) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const parent = canvas.parentElement;
    const rect = (parent || canvas).getBoundingClientRect();
    const w = Math.max(280, Math.round(rect.width || canvas.clientWidth || 320));
    const h = Math.max(158, Math.round(rect.height || canvas.clientHeight || (w * 9) / 16));
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    canvas.style.width = `${w}px`;
    canvas.style.height = `${h}px`;
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w, h };
  }

  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function paintAirliner(ctx, dx, dy, scale, pitch) {
    ctx.save();
    ctx.translate(dx, dy);
    if (pitch) ctx.rotate(pitch);
    ctx.scale(scale, scale);
    ctx.translate(-320, -110);

    ctx.fillStyle = "rgba(4,17,31,0.28)";
    ctx.beginPath();
    ctx.ellipse(340, 178, 210, 11, 0, 0, Math.PI * 2);
    ctx.fill();

    const wing = ctx.createLinearGradient(268, 118, 610, 168);
    wing.addColorStop(0, "#eef3f8");
    wing.addColorStop(1, "#9aabc0");
    ctx.fillStyle = wing;
    ctx.fill(new Path2D("M438 118 L602 92 L618 108 L520 128 L438 130 Z"));
    ctx.fill(new Path2D("M268 120 L430 148 L390 168 L250 138 Z"));

    const fuse = ctx.createLinearGradient(0, 70, 0, 148);
    fuse.addColorStop(0, "#ffffff");
    fuse.addColorStop(0.38, "#f4f7fb");
    fuse.addColorStop(0.72, "#c9d5e6");
    fuse.addColorStop(1, "#8ea0b8");
    ctx.fillStyle = fuse;
    ctx.fill(new Path2D("M70 112 C88 78 130 70 188 74 L470 78 C530 80 572 90 598 108 C572 132 520 142 430 144 L200 148 C130 148 86 140 70 112 Z"));
    ctx.fillStyle = "rgba(255,255,255,0.55)";
    ctx.fill(new Path2D("M78 108 C96 86 140 82 188 84 L430 86 C500 88 560 98 592 114 C560 118 500 116 430 114 L188 112 C140 112 98 114 78 108 Z"));

    ctx.fillStyle = "#9ec9ff";
    ctx.beginPath();
    ctx.ellipse(118, 98, 22, 12, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#cfe6ff";
    ctx.fill(new Path2D("M98 98 Q118 86 138 98 Q118 104 98 98 Z"));

    ctx.fillStyle = "#1a334d";
    for (let i = 0; i < 16; i += 1) {
      ctx.beginPath();
      ctx.ellipse(168 + i * 18, i > 14 ? 101 : 100, 5, 3.4, 0, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.strokeStyle = "#0b2a5c";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(132, 118);
    ctx.lineTo(500, 118);
    ctx.stroke();
    ctx.strokeStyle = "#e6a51a";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(132, 122);
    ctx.lineTo(500, 122);
    ctx.stroke();

    ctx.strokeStyle = "rgba(255,255,255,0.35)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(300, 138);
    ctx.lineTo(418, 158);
    ctx.stroke();

    const eng = ctx.createLinearGradient(0, 132, 0, 188);
    eng.addColorStop(0, "#d8e0ea");
    eng.addColorStop(0.5, "#6d7c90");
    eng.addColorStop(1, "#2c3644");
    ctx.save();
    ctx.translate(318, 150);
    ctx.fillStyle = eng;
    ctx.beginPath();
    ctx.ellipse(0, 18, 22, 20, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#1b2430";
    ctx.beginPath();
    ctx.ellipse(-14, 18, 7, 14, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "rgba(110,200,255,0.55)";
    ctx.beginPath();
    ctx.ellipse(-16, 18, 3.5, 8, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#9aa8ba";
    roundRect(ctx, -6, 2, 10, 14, 2);
    ctx.fill();
    ctx.restore();

    const tail = ctx.createLinearGradient(520, 92, 568, 18);
    tail.addColorStop(0, "#0b2a5c");
    tail.addColorStop(1, "#1d5de0");
    ctx.fillStyle = tail;
    ctx.fill(new Path2D("M520 86 L568 18 L592 22 L560 92 Z"));
    ctx.strokeStyle = "#ffd56a";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(528, 78);
    ctx.lineTo(562, 28);
    ctx.stroke();
    ctx.fillStyle = "#c5d0de";
    ctx.fill(new Path2D("M530 100 L610 86 L618 98 L538 112 Z"));
    ctx.fillStyle = "#d7e3f0";
    ctx.fill(new Path2D("M210 78 L226 58 L246 62 L232 82 Z"));
    ctx.fillStyle = "#b7c4d4";
    ctx.fill(new Path2D("M72 108 C60 112 58 118 70 122"));

    ctx.restore();
  }

  function drawPlane(ctx, x, y, scale) {
    paintAirliner(ctx, x, y, 0.095 * scale, -0.12);
  }

  function drawLapse(ctx, w, h, concept, t) {
    const maxFt = concept.maxFt || 10000;
    const rate = concept.rateC || 2;
    const sl = concept.seaLevelC ?? 15;
    const alt = Math.min(maxFt, t * maxFt);
    const temp = sl - rate * (alt / 1000);
    const ground = h * 0.18;
    const topPad = 28;
    const yFor = (feet) => h - ground - (feet / maxFt) * (h - ground - topPad);

    const sky = ctx.createLinearGradient(0, 0, 0, h);
    sky.addColorStop(0, "#0b1a38");
    sky.addColorStop(0.45, "#3a5f9a");
    sky.addColorStop(0.78, "#f0a56a");
    sky.addColorStop(1, "#6b8f4a");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);

    ctx.fillStyle = "#4d6a32";
    ctx.fillRect(0, h - ground, w, ground);
    ctx.fillStyle = "#3d5428";
    ctx.beginPath();
    ctx.moveTo(0, h - ground);
    ctx.quadraticCurveTo(w * 0.25, h - ground - 18, w * 0.5, h - ground);
    ctx.quadraticCurveTo(w * 0.75, h - ground + 10, w, h - ground - 8);
    ctx.lineTo(w, h);
    ctx.lineTo(0, h);
    ctx.fill();

    ctx.strokeStyle = "rgba(255,255,255,0.35)";
    ctx.fillStyle = "rgba(255,255,255,0.82)";
    ctx.font = "11px Manrope, sans-serif";
    ctx.textAlign = "left";
    for (let ft = 0; ft <= maxFt; ft += 2000) {
      const y = yFor(ft);
      ctx.beginPath();
      ctx.moveTo(8, y);
      ctx.lineTo(w - 8, y);
      ctx.stroke();
      ctx.fillText(`${ft.toLocaleString()} ft`, 12, y - 4);
    }

    const xPlane = w * 0.58;
    ctx.strokeStyle = "rgba(255,213,106,0.55)";
    ctx.lineWidth = 2;
    ctx.setLineDash([5, 5]);
    ctx.beginPath();
    ctx.moveTo(xPlane, yFor(0));
    ctx.lineTo(xPlane, yFor(alt));
    ctx.stroke();
    ctx.setLineDash([]);

    for (let ft = 1000; ft <= alt; ft += 1000) {
      const y = yFor(ft);
      const drop = sl - rate * (ft / 1000);
      const flash = alt - ft < 350;
      ctx.fillStyle = flash ? "#ffd56a" : "rgba(255,255,255,0.92)";
      ctx.font = flash ? "bold 15px Manrope, sans-serif" : "12px Manrope, sans-serif";
      ctx.textAlign = "right";
      ctx.fillText(`−${rate}°C → ${drop.toFixed(0)}°C`, w - 14, y + 4);
      ctx.fillStyle = "#ffd56a";
      ctx.beginPath();
      ctx.arc(xPlane, y, flash ? 5 : 3, 0, Math.PI * 2);
      ctx.fill();
    }

    drawPlane(ctx, xPlane + 8, yFor(alt), 1);

    ctx.fillStyle = "rgba(4,12,24,0.72)";
    roundRect(ctx, w * 0.28, 10, w * 0.44, 44, 10);
    ctx.fill();
    ctx.fillStyle = "#ffd56a";
    ctx.font = "bold 12px Manrope, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(concept.title || "ISA lapse rate", w * 0.5, 28);
    ctx.fillStyle = "#fff";
    ctx.font = "11px Manrope, sans-serif";
    ctx.fillText(`Falls ${rate}°C every 1,000 ft`, w * 0.5, 44);

    ctx.fillStyle = "rgba(4,12,24,0.78)";
    roundRect(ctx, 10, h - 58, 150, 48, 10);
    ctx.fill();
    ctx.fillStyle = "#9ad7ff";
    ctx.font = "11px Manrope, sans-serif";
    ctx.textAlign = "left";
    ctx.fillText("ALTITUDE", 22, h - 38);
    ctx.fillStyle = "#fff";
    ctx.font = "bold 18px Fraunces, serif";
    ctx.fillText(`${Math.round(alt).toLocaleString()} ft`, 22, h - 16);

    ctx.fillStyle = "rgba(4,12,24,0.78)";
    roundRect(ctx, w - 160, h - 58, 150, 48, 10);
    ctx.fill();
    ctx.fillStyle = temp > 0 ? "#ffb4a2" : "#9ad7ff";
    ctx.font = "11px Manrope, sans-serif";
    ctx.textAlign = "left";
    ctx.fillText("TEMPERATURE", w - 148, h - 38);
    ctx.fillStyle = "#fff";
    ctx.font = "bold 18px Fraunces, serif";
    const sign = temp > 0 ? "+" : "";
    ctx.fillText(`${sign}${temp.toFixed(1)}°C`, w - 148, h - 16);
  }

  function drawLift(ctx, w, h, _concept, t) {
    const sky = ctx.createLinearGradient(0, 0, 0, h);
    sky.addColorStop(0, "#7ec8ff");
    sky.addColorStop(1, "#d7ecff");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);
    const cx = w * 0.5;
    const cy = h * 0.55;
    ctx.fillStyle = "#1a2740";
    ctx.beginPath();
    ctx.moveTo(cx - 90, cy);
    ctx.quadraticCurveTo(cx, cy - 48 - t * 6, cx + 90, cy + 4);
    ctx.quadraticCurveTo(cx, cy + 18, cx - 90, cy);
    ctx.fill();
    ctx.strokeStyle = "rgba(20,40,80,0.45)";
    for (let i = 0; i < 6; i += 1) {
      const y = cy - 70 + i * 10;
      const speed = (t * 80 + i * 18) % (w * 0.7);
      ctx.beginPath();
      ctx.moveTo(cx - 120 + speed * 0.2, y);
      ctx.quadraticCurveTo(cx, y - 22, cx + 80 + speed * 0.15, y + 6);
      ctx.stroke();
    }
    ctx.fillStyle = "#c43c6a";
    ctx.font = "bold 14px Manrope, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Lower pressure  ↑  Lift", cx, cy - 70);
    ctx.fillStyle = "#1a2740";
    ctx.fillText("Higher pressure", cx, cy + 48);
    ctx.fillStyle = "#08305a";
    ctx.font = "bold 13px Manrope, sans-serif";
    ctx.fillText("Air over a cambered wing is faster — pressure drops — net lift", cx, 28);
  }

  function drawIls(ctx, w, h, _concept, t) {
    ctx.fillStyle = "#081828";
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#2f6b3a";
    ctx.fillRect(0, h * 0.72, w, h * 0.28);
    ctx.fillStyle = "#4a4a4a";
    ctx.fillRect(w * 0.12, h * 0.7, w * 0.76, 10);
    const startX = w * 0.18;
    const startY = h * 0.22;
    const endX = w * 0.78;
    const endY = h * 0.7;
    ctx.strokeStyle = "#ffd56a";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(startX, startY);
    ctx.lineTo(endX, endY);
    ctx.stroke();
    const p = 0.08 + t * 0.84;
    drawPlane(ctx, startX + (endX - startX) * p, startY + (endY - startY) * p, 0.9);
    ctx.fillStyle = "#fff";
    ctx.font = "bold 16px Manrope, sans-serif";
    ctx.textAlign = "left";
    ctx.fillText("ILS glide path ≈ 3°", 16, 28);
    ctx.font = "12px Manrope, sans-serif";
    ctx.fillText("The beam slopes down to the runway — follow it, do not dive steeper.", 16, 48);
  }

  function drawNationality(ctx, w, h, _concept, t) {
    const sky = ctx.createLinearGradient(0, 0, 0, h);
    sky.addColorStop(0, "#7ec4ff");
    sky.addColorStop(0.45, "#cfe9ff");
    sky.addColorStop(0.78, "#9bb6c8");
    sky.addColorStop(1, "#6b7c86");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#5c6770";
    ctx.fillRect(0, h * 0.7, w, h * 0.3);
    ctx.fillStyle = "#c5ccd1";
    ctx.fillRect(0, h * 0.7, w, 10);
    ctx.fillStyle = "#9aa3aa";
    for (let x = 20; x < w; x += 48) {
      ctx.fillRect(x, h * 0.7 + 18, 28, 4);
    }

    const enter = Math.min(1, t / 0.2);
    const zoom = 1 + Math.min(0.45, Math.max(0, t - 0.28) * 0.9);
    const scale = (Math.min(w, h * 1.7) / 640) * 1.05 * zoom;
    const cx = w * (0.38 + 0.08 * enter) + (zoom - 1) * w * 0.12;
    const cy = h * 0.5;

    paintAirliner(ctx, cx, cy, scale, 0);

    const markAlpha = Math.max(0, Math.min(1, (t - 0.18) / 0.16));
    const fontPx = Math.max(14, 22 * scale * 1.8);
    ctx.save();
    ctx.globalAlpha = markAlpha;
    ctx.fillStyle = "#0b1c33";
    ctx.font = `bold ${fontPx}px Manrope, sans-serif`;
    ctx.textAlign = "left";
    const mx = cx + 70 * scale;
    const my = cy - 8 * scale;
    ctx.fillText("VT-ABC", mx, my);
    ctx.globalAlpha = 1;
    if (t > 0.42) {
      ctx.strokeStyle = "#ffd56a";
      ctx.lineWidth = 3;
      ctx.strokeRect(mx - 4, my - fontPx + 2, fontPx * 1.15, fontPx + 6);
    }
    if (t > 0.62) {
      ctx.strokeStyle = "#7ec8ff";
      ctx.lineWidth = 2.5;
      ctx.strokeRect(mx + fontPx * 1.35, my - fontPx + 2, fontPx * 2.05, fontPx + 6);
    }
    ctx.restore();

    ctx.fillStyle = "rgba(4,12,24,0.78)";
    roundRect(ctx, w * 0.18, 10, w * 0.64, 44, 10);
    ctx.fill();
    ctx.fillStyle = "#ffd56a";
    ctx.font = "bold 13px Manrope, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Nationality mark on the aeroplane", w * 0.5, 28);
    ctx.fillStyle = "#fff";
    ctx.font = "12px Manrope, sans-serif";
    ctx.fillText("Painted on the fuselage (and under the wing)", w * 0.5, 44);

    if (t > 0.42) {
      const pulse = 0.75 + 0.25 * Math.sin(t * 18);
      ctx.globalAlpha = pulse;
      ctx.fillStyle = "rgba(4,12,24,0.82)";
      roundRect(ctx, 12, h - 86, 168, 52, 10);
      ctx.fill();
      ctx.fillStyle = "#ffd56a";
      ctx.font = "bold 11px Manrope, sans-serif";
      ctx.textAlign = "left";
      ctx.fillText("NATIONALITY MARK", 24, h - 64);
      ctx.fillStyle = "#fff";
      ctx.font = "bold 22px Fraunces, serif";
      ctx.fillText("VT  =  India", 24, h - 42);
      ctx.globalAlpha = 1;
    }
    if (t > 0.62) {
      ctx.fillStyle = "rgba(4,12,24,0.82)";
      roundRect(ctx, w - 180, h - 86, 168, 52, 10);
      ctx.fill();
      ctx.fillStyle = "#9ad7ff";
      ctx.font = "bold 11px Manrope, sans-serif";
      ctx.textAlign = "left";
      ctx.fillText("REGISTRATION", w - 168, h - 64);
      ctx.fillStyle = "#fff";
      ctx.font = "bold 22px Fraunces, serif";
      ctx.fillText("ABC  this a/c", w - 168, h - 42);
    }

    if (t > 0.78) {
      ctx.fillStyle = "rgba(4,12,24,0.88)";
      roundRect(ctx, w * 0.22, h * 0.78, w * 0.56, 36, 10);
      ctx.fill();
      ctx.fillStyle = "#fff";
      ctx.font = "12px Manrope, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("Same VT-ABC is also painted under the wing", w * 0.5, h * 0.78 + 24);
    }
  }

  function drawLatNm(ctx, w, h, _concept, t) {
    ctx.fillStyle = "#0b1c33";
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = "#7ec8ff";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(w * 0.32, h * 0.52, 70, 0, Math.PI * 2);
    ctx.stroke();
    const sweep = t * Math.PI / 36;
    ctx.fillStyle = "#ffd56a";
    ctx.beginPath();
    ctx.moveTo(w * 0.32, h * 0.52);
    ctx.arc(w * 0.32, h * 0.52, 70, -Math.PI / 2, -Math.PI / 2 + sweep);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "#fff";
    ctx.font = "bold 18px Fraunces, serif";
    ctx.fillText("1° of latitude ≈ 60 NM", w * 0.58, h * 0.4);
    ctx.font = "13px Manrope, sans-serif";
    ctx.fillText("Because 1 NM is 1 minute of latitude,", w * 0.58, h * 0.5);
    ctx.fillText("and 60 minutes make 1 degree.", w * 0.58, h * 0.58);
  }

  function fillSunset(ctx, w, h) {
    const sky = ctx.createLinearGradient(0, 0, 0, h);
    sky.addColorStop(0, "#0b1a38");
    sky.addColorStop(0.42, "#3a5f9a");
    sky.addColorStop(0.74, "#f0a56a");
    sky.addColorStop(1, "#6b8f4a");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#4d6a32";
    ctx.beginPath();
    ctx.moveTo(0, h * 0.78);
    ctx.quadraticCurveTo(w * 0.3, h * 0.7, w * 0.55, h * 0.8);
    ctx.quadraticCurveTo(w * 0.8, h * 0.88, w, h * 0.76);
    ctx.lineTo(w, h);
    ctx.lineTo(0, h);
    ctx.fill();
  }

  function hud(ctx, x, y, bw, bh, title, body, accent) {
    ctx.fillStyle = "rgba(4,12,24,0.82)";
    roundRect(ctx, x, y, bw, bh, 10);
    ctx.fill();
    ctx.fillStyle = accent || "#ffd56a";
    ctx.font = "bold 11px Manrope, sans-serif";
    ctx.textAlign = "left";
    ctx.fillText(title, x + 12, y + 18);
    ctx.fillStyle = "#fff";
    ctx.font = "13px Manrope, sans-serif";
    const words = String(body || "").split(/\s+/);
    let line = "";
    let yy = y + 38;
    let n = 0;
    words.forEach((word) => {
      const test = line ? `${line} ${word}` : word;
      if (ctx.measureText(test).width > bw - 24 && line) {
        if (n < 3) ctx.fillText(line, x + 12, yy);
        line = word;
        yy += 16;
        n += 1;
      } else line = test;
    });
    if (line && n < 4) ctx.fillText(line, x + 12, yy);
  }

  function letters() {
    return ["A", "B", "C", "D"];
  }

  function optionLine(concept, index) {
    const L = letters();
    const opt = (concept.options || [])[index];
    if (index == null || index < 0) return "Not answered";
    return `${L[index] || ""}. ${String(opt || "").slice(0, 72)}`;
  }

  function drawLessonSky(ctx, w, h, concept, t) {
    fillSunset(ctx, w, h);
    const x = w * (0.1 + t * 0.62);
    const y = h * (0.42 + Math.sin(t * 6) * 0.03);
    paintAirliner(ctx, x, y, Math.min(w, h * 1.6) / 900, -0.08);
    hud(ctx, w * 0.18, 8, w * 0.64, 40, concept.title || "Explanation", concept.hint || "", "#ffd56a");
    if (t > 0.22) {
      hud(ctx, 10, h - 118, w * 0.46, 100, "YOUR ANSWER", optionLine(concept, concept.chosen), "#ff6b8a");
    }
    if (t > 0.48) {
      hud(ctx, w * 0.52, h - 118, w * 0.46, 100, "CORRECT", optionLine(concept, concept.answer), "#3ee0a0");
    }
  }

  function drawIcao(ctx, w, h, concept, t) {
    fillSunset(ctx, w, h);
    ctx.strokeStyle = "rgba(255,255,255,0.55)";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(w * 0.32, h * 0.52, 70, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.ellipse(w * 0.32, h * 0.52, 70, 28, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(w * 0.32, h * 0.52 - 70);
    ctx.lineTo(w * 0.32, h * 0.52 + 70);
    ctx.stroke();
    paintAirliner(ctx, w * (0.62 + t * 0.12), h * 0.4, 0.22, -0.1);
    hud(ctx, w * 0.08, 10, w * 0.84, 44, "ICAO  ·  Chicago Convention", "Standards for every contracting State", "#ffd56a");
    if (t > 0.28) hud(ctx, 12, h - 92, w * 0.42, 76, "ICAO", "Writes SARPs. India is a contracting State.", "#9ad7ff");
    if (t > 0.55) hud(ctx, w * 0.52, h - 92, w * 0.46, 76, "DGCA India", "Turns those standards into Indian civil rules.", "#3ee0a0");
  }

  function drawTraffic(ctx, w, h, _concept, t) {
    fillSunset(ctx, w, h);
    const a = Math.min(1, t / 0.7);
    paintAirliner(ctx, w * (0.18 + a * 0.28), h * 0.42, 0.2, 0);
    paintAirliner(ctx, w * (0.82 - a * 0.28), h * 0.5, 0.2, 3.14);
    hud(ctx, w * 0.16, 10, w * 0.68, 44, "Head-on", "Both aeroplanes alter to the RIGHT", "#ffd56a");
    if (t > 0.55) {
      hud(ctx, 16, h - 70, w - 32, 54, "Converging", "The one on your RIGHT has right of way. You give way.", "#9ad7ff");
    }
  }

  function drawAltimeter(ctx, w, h, _concept, t) {
    ctx.fillStyle = "#10243c";
    ctx.fillRect(0, 0, w, h);
    const cx = w * 0.32;
    const cy = h * 0.52;
    ctx.fillStyle = "#0b1524";
    ctx.beginPath();
    ctx.arc(cx, cy, 78, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#ffd56a";
    ctx.lineWidth = 4;
    ctx.stroke();
    ctx.strokeStyle = "#fff";
    ctx.lineWidth = 2;
    for (let i = 0; i < 10; i += 1) {
      const a = (i / 10) * Math.PI * 2 - Math.PI / 2;
      ctx.beginPath();
      ctx.moveTo(cx + Math.cos(a) * 62, cy + Math.sin(a) * 62);
      ctx.lineTo(cx + Math.cos(a) * 72, cy + Math.sin(a) * 72);
      ctx.stroke();
    }
    const ang = -Math.PI / 2 + t * Math.PI * 1.4;
    ctx.strokeStyle = "#3ee0a0";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(cx + Math.cos(ang) * 48, cy + Math.sin(ang) * 48);
    ctx.stroke();
    paintAirliner(ctx, w * 0.74, h * 0.38, 0.2, -0.12);
    hud(ctx, w * 0.5, h * 0.58, w * 0.46, 70, t < 0.5 ? "QNH" : "QFE", t < 0.5 ? "Altitude above mean sea level" : "Height above the aerodrome", "#ffd56a");
    hud(ctx, w * 0.18, 10, w * 0.64, 40, "Altimeter setting", "Sub-scale changes what the needles mean", "#9ad7ff");
  }

  function drawHypoxia(ctx, w, h, concept, t) {
    drawLapse(ctx, w, h, { ...concept, rateC: 2, seaLevelC: 15, maxFt: 14000, title: "Oxygen with altitude" }, t);
    ctx.fillStyle = "rgba(4,12,24,0.82)";
    roundRect(ctx, w * 0.22, h * 0.42, w * 0.56, 48, 10);
    ctx.fill();
    ctx.fillStyle = "#ffb4a2";
    ctx.font = "bold 14px Manrope, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Higher → less O₂ partial pressure → hypoxia", w * 0.5, h * 0.42 + 30);
  }

  function drawVor(ctx, w, h, _concept, t) {
    ctx.fillStyle = "#071422";
    ctx.fillRect(0, 0, w, h);
    const cx = w * 0.36;
    const cy = h * 0.54;
    ctx.strokeStyle = "rgba(158,201,255,0.45)";
    ctx.lineWidth = 1;
    for (let i = 0; i < 12; i += 1) {
      const a = (i / 12) * Math.PI * 2;
      ctx.beginPath();
      ctx.moveTo(cx, cy);
      ctx.lineTo(cx + Math.cos(a) * 90, cy + Math.sin(a) * 90);
      ctx.stroke();
    }
    ctx.fillStyle = "#ffd56a";
    ctx.beginPath();
    ctx.arc(cx, cy, 8, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#fff";
    ctx.font = "bold 11px Manrope, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("VOR", cx, cy + 4);
    const a = -Math.PI / 2 + 0.4;
    const r = 40 + t * 70;
    paintAirliner(ctx, cx + Math.cos(a) * r, cy + Math.sin(a) * r, 0.16, a);
    hud(ctx, 12, 10, w - 24, 44, "Radials FROM the station", "A radial is the magnetic bearing from the VOR", "#ffd56a");
    if (t > 0.45) hud(ctx, w * 0.52, h - 80, w * 0.44, 64, "090° radial", "Aeroplane outbound on 090 FROM", "#3ee0a0");
  }

  function drawWind(ctx, w, h, _concept, t) {
    fillSunset(ctx, w, h);
    const cx = w * 0.36;
    const cy = h * 0.52;
    ctx.strokeStyle = "#9ad7ff";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(cx, cy, 62, 0, Math.PI * 2);
    ctx.stroke();
    ctx.fillStyle = "#ff6b8a";
    ctx.font = "bold 16px Manrope, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("LOW", cx, cy + 6);
    const a = t * Math.PI * 2;
    ctx.strokeStyle = "#ffd56a";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(cx, cy, 48, a, a + 1.4);
    ctx.stroke();
    paintAirliner(ctx, cx + Math.cos(a) * 48, cy + Math.sin(a) * 48, 0.12, a + 1.2);
    hud(ctx, w * 0.58, 80, w * 0.38, 90, "N hemisphere", "Wind anticlockwise around a LOW, clockwise around a HIGH", "#ffd56a");
  }

  function drawFronts(ctx, w, h, _concept, t) {
    const sky = ctx.createLinearGradient(0, 0, 0, h);
    sky.addColorStop(0, "#9bb8d4");
    sky.addColorStop(1, "#e8eef4");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#6b8f4a";
    ctx.fillRect(0, h * 0.72, w, h * 0.28);
    ctx.fillStyle = "#c43c6a";
    ctx.beginPath();
    ctx.moveTo(0, h * 0.72);
    ctx.lineTo(w * 0.42, h * 0.72 - t * 40);
    ctx.lineTo(w * 0.42, h * 0.72);
    ctx.fill();
    ctx.fillStyle = "#e07a3a";
    ctx.beginPath();
    ctx.moveTo(w * 0.42, h * 0.72);
    ctx.lineTo(w, h * 0.42);
    ctx.lineTo(w, h * 0.72);
    ctx.fill();
    paintAirliner(ctx, w * 0.22, h * 0.38, 0.18, -0.15);
    hud(ctx, 12, 10, w * 0.44, 58, "Cold front", "Steep. Showers / CB.", "#7ec8ff");
    hud(ctx, w * 0.5, 10, w * 0.48, 58, "Warm front", "Gentle slope. Layered cloud.", "#ffd56a");
  }

  function drawCompass(ctx, w, h, _concept, t) {
    ctx.fillStyle = "#10243c";
    ctx.fillRect(0, 0, w, h);
    const cx = w * 0.5;
    const cy = h * 0.52;
    ctx.strokeStyle = "#ffd56a";
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.arc(cx, cy, 80, 0, Math.PI * 2);
    ctx.stroke();
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(t * 0.4);
    ctx.fillStyle = "#ff6b8a";
    ctx.beginPath();
    ctx.moveTo(0, -70);
    ctx.lineTo(10, 8);
    ctx.lineTo(-10, 8);
    ctx.fill();
    ctx.fillStyle = "#fff";
    ctx.font = "bold 18px Manrope, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("N", 0, -86);
    ctx.restore();
    hud(ctx, 16, 10, w - 32, 44, "Magnetic heading", "Compass → magnetic north. Variation is the angle to true north.", "#ffd56a");
  }

  function drawStorm(ctx, w, h, _concept, t) {
    fillSunset(ctx, w, h);
    ctx.fillStyle = "#2a3344";
    ctx.beginPath();
    ctx.moveTo(w * 0.55, h * 0.78);
    ctx.quadraticCurveTo(w * 0.48, h * 0.4, w * 0.62, h * 0.22);
    ctx.quadraticCurveTo(w * 0.92, h * 0.18 + t * 8, w * 0.88, h * 0.78);
    ctx.fill();
    ctx.fillStyle = "#1a2230";
    ctx.beginPath();
    ctx.ellipse(w * 0.72, h * 0.28, 90, 28, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#9ad7ff";
    for (let i = 0; i < 6; i += 1) {
      const x = w * 0.6 + (i * 14 + t * 40) % 80;
      ctx.fillRect(x, h * 0.5, 2, 18);
    }
    paintAirliner(ctx, w * (0.18 + t * 0.12), h * 0.4, 0.22, -0.05);
    hud(ctx, 12, 10, w - 24, 44, "Stay clear of CB", "Turbulence, hail, icing, lightning, wind shear", "#ffb4a2");
  }

  function drawClouds(ctx, w, h, _concept, t) {
    const sky = ctx.createLinearGradient(0, 0, 0, h);
    sky.addColorStop(0, "#8eb6d8");
    sky.addColorStop(1, "#d9e6f2");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#6b8f4a";
    ctx.fillRect(0, h * 0.7, w, h * 0.3);
    ctx.fillStyle = "rgba(255,255,255,0.88)";
    ctx.beginPath();
    ctx.ellipse(w * 0.3, h * 0.32, 70 + t * 8, 28, 0, 0, Math.PI * 2);
    ctx.ellipse(w * 0.42, h * 0.3, 50, 24, 0, 0, Math.PI * 2);
    ctx.ellipse(w * 0.7, h * 0.72, 120, 22, 0, 0, Math.PI * 2);
    ctx.fill();
    paintAirliner(ctx, w * 0.68, h * 0.38, 0.2, -0.1);
    hud(ctx, 12, 10, w - 24, 44, "Cloud, fog, mist, haze", "Fog is cloud on the surface. All of them cut visibility.", "#0b1c33");
  }

  function drawRadar(ctx, w, h, _concept, t) {
    ctx.fillStyle = "#04140c";
    ctx.fillRect(0, 0, w, h);
    const cx = w * 0.36;
    const cy = h * 0.54;
    ctx.strokeStyle = "rgba(62,224,160,0.35)";
    for (let r = 24; r <= 90; r += 22) {
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.stroke();
    }
    const sweep = t * Math.PI * 2;
    ctx.fillStyle = "rgba(62,224,160,0.18)";
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.arc(cx, cy, 90, sweep, sweep + 0.5);
    ctx.fill();
    const blipA = -0.6;
    ctx.fillStyle = "#3ee0a0";
    ctx.beginPath();
    ctx.arc(cx + Math.cos(blipA) * 58, cy + Math.sin(blipA) * 58, 5, 0, Math.PI * 2);
    ctx.fill();
    paintAirliner(ctx, w * 0.78, h * 0.36, 0.18, -0.1);
    hud(ctx, 12, 10, w - 24, 44, "Radar / DME", "Sweep finds the aeroplane. DME returns slant range in NM.", "#3ee0a0");
  }

  function drawAnswerBoard(ctx, w, h, concept, t) {
    drawLessonSky(ctx, w, h, concept, t);
  }

  function renderer(id) {
    if (id === "lift") return drawLift;
    if (id === "ils") return drawIls;
    if (id === "lat-nm") return drawLatNm;
    if (id === "nationality-mark") return drawNationality;
    if (id === "icao") return drawIcao;
    if (id === "traffic") return drawTraffic;
    if (id === "altimeter") return drawAltimeter;
    if (id === "hypoxia") return drawHypoxia;
    if (id === "vor") return drawVor;
    if (id === "wind") return drawWind;
    if (id === "fronts") return drawFronts;
    if (id === "compass") return drawCompass;
    if (id === "storm") return drawStorm;
    if (id === "clouds") return drawClouds;
    if (id === "radar") return drawRadar;
    if (id === "lesson-sky" || id === "answer-board") return drawLessonSky;
    return drawLapse;
  }

  function drawFrame(concept, canvas, t) {
    const { ctx, w, h } = size(canvas);
    renderer(concept.id)(ctx, w, h, concept, Math.max(0, Math.min(1, t)));
  }

  function play(concept, canvas, hooks) {
    stop();
    running = true;
    onProgress = hooks && hooks.onProgress;
    const duration = concept.durationMs || 12000;
    const started = performance.now();
    const tick = (now) => {
      if (!running) return;
      const t = Math.min(1, (now - started) / duration);
      drawFrame(concept, canvas, t);
      if (onProgress) onProgress(t);
      if (t < 1) raf = window.requestAnimationFrame(tick);
      else if (hooks && hooks.onDone) hooks.onDone();
    };
    raf = window.requestAnimationFrame(tick);
  }

  return { play, stop, drawFrame };
})();
window.ConceptVideos = ConceptVideos;
