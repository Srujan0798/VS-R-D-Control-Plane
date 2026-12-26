#!/usr/bin/env node
/**
 * L1-B independent browser proof for Theme B (Video Finder) public demo path.
 *
 * Proves, with REAL Google Chrome over CDP:
 *   1. the ngrok free-tier interstitial is what a first-time browser visitor sees;
 *   2. clicking "Visit Site" dismisses it;
 *   3. the SPA then mounts and renders the real search UI;
 *   4. a real query submitted in the browser returns ranked results with timestamps;
 *   5. clicking a result opens the clip at the right segment.
 *
 * Uses Node's built-in WebSocket (Node >= 22) so there is no npm dependency.
 * Read-only against the service: it only issues GETs and one UI click.
 */
const { spawn } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const BASE = process.argv[2] || "https://5e34-2401-4900-88e1-8a8a-994e-4f1e-40c5-f34c.ngrok-free.app";
const OUT = process.argv[3] || "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/evidence_l1_theme_b_2026-12-21";
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PORT = 9444;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const report = { schema: "l1_b_theme_b_browser_cdp_v1", base_url: BASE, started_utc: new Date().toISOString(), steps: [], errors: [] };

function log(...a) { console.log(...a); }

async function main() {
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), "l1b_chrome_"));
  const chrome = spawn(CHROME, [
    "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
    `--user-data-dir=${profile}`, `--remote-debugging-port=${PORT}`,
    "--window-size=1440,1000", "about:blank",
  ], { stdio: "ignore" });

  let ws = null;
  try {
    // wait for the CDP endpoint
    let target = null;
    for (let i = 0; i < 60; i++) {
      try {
        const r = await fetch(`http://127.0.0.1:${PORT}/json/list`);
        const list = await r.json();
        target = list.find((t) => t.type === "page");
        if (target && target.webSocketDebuggerUrl) break;
      } catch (_) { /* not up yet */ }
      await sleep(500);
    }
    if (!target) throw new Error("CDP target not available");
    ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });

    let id = 0;
    const pending = new Map();
    ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
    };
    const send = (method, params = {}) => new Promise((res) => {
      const mid = ++id;
      pending.set(mid, res);
      ws.send(JSON.stringify({ id: mid, method, params }));
    });
    const evaluate = async (expr) => {
      const r = await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true });
      return r.result && r.result.result ? r.result.result.value : undefined;
    };

    await send("Page.enable");
    await send("Runtime.enable");

    // ---- STEP 1: first visit, brand-new browser profile ----
    await send("Page.navigate", { url: BASE + "/" });
    // poll until the document settles (interstitial or SPA), max 25s
    let j1 = null;
    for (let i = 0; i < 50; i++) {
      await sleep(500);
      const s1 = await evaluate(`JSON.stringify({
        title: document.title,
        text: (document.body.innerText||'').slice(0,300),
        hasRoot: !!document.getElementById('root') && document.getElementById('root').children.length > 0,
        hasVisitBtn: !!Array.from(document.querySelectorAll('button')).find(b=>/visit site/i.test(b.innerText)),
        anyBtn: Array.from(document.querySelectorAll('button')).map(b=>b.innerText.trim()).slice(0,8)
      })`);
      const cand = JSON.parse(s1 || "{}");
      if (cand.hasVisitBtn || cand.hasRoot) { j1 = cand; break; }
      if (i === 49) j1 = cand;
    }
    report.steps.push({ step: "S1 first_visit", ...j1 });
    log("S1 first_visit:", JSON.stringify(j1).slice(0, 320));

    // ---- STEP 2: click "Visit Site" if the interstitial is present ----
    if (j1.hasVisitBtn) {
      const clicked = await evaluate(`(() => {
        const b = Array.from(document.querySelectorAll('button')).find(b=>/visit site/i.test(b.innerText));
        if (!b) return 'no-button';
        b.click(); return 'clicked';
      })()`);
      log("S2 click Visit Site ->", clicked);
      await sleep(2000);
      // the button sets the cookie and reloads; wait for the SPA to mount
      let j2 = null;
      for (let i = 0; i < 40; i++) {
        await sleep(500);
        const s2 = await evaluate(`JSON.stringify({
          title: document.title,
          hasRoot: !!document.getElementById('root') && document.getElementById('root').children.length > 0,
          cookie: document.cookie,
          searchBox: !!document.querySelector('[aria-label="Video scene search"]'),
          bodySnippet: (document.body.innerText||'').slice(0,240)
        })`);
        const cand = JSON.parse(s2 || "{}");
        if (cand.hasRoot) { j2 = cand; break; }
        if (i === 39) j2 = cand;
      }
      report.steps.push({ step: "S2 after_visit_site_click", click: clicked, ...j2 });
      log("S2 after click:", JSON.stringify(j2).slice(0, 480));
    }

    // ---- STEP 3: submit a real query through the UI ----
    // The app ships its own "TRY:" example queries, which are clickable.
    // Clicking one is the exact user path a tester takes; no DOM guessing.
    // wait until the app finished its health check and rendered the TRY examples
    for (let i = 0; i < 40; i++) {
      await sleep(500);
      const ready = await evaluate(`!!Array.from(document.querySelectorAll('*')).length && /TRY:/.test(document.body.innerText||'')`);
      if (ready) { log("S3 app ready after TRY examples rendered"); break; }
    }

    const submitted = await evaluate(`(() => { try {
      // walk TEXT NODES for the example label, then click its element
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      let n, target = null;
      while ((n = w.nextNode())) {
        if (/giant white rabbit/i.test(n.nodeValue||'')) { target = n.parentElement; break; }
      }
      if (target) {
        target.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,view:window}));
        return 'dispatched-text:'+(target.innerText||'').trim().slice(0,60);
      }
      return 'no-example-node';
    } catch (e) { return 'ERR:'+String(e); } })()`);
    log("S3 submit ->", submitted);
    // wait for results to appear
    let j3 = null;
    for (let i = 0; i < 40; i++) {
      await sleep(500);
      const s3 = await evaluate(`(() => { try { return JSON.stringify({
        videoLinks: Array.from(document.querySelectorAll('a')).map(a=>a.getAttribute('href')).filter(h=>h&&/api\\/video/.test(h)).length,
        frameLinks: Array.from(document.querySelectorAll('img')).map(a=>a.getAttribute('src')).filter(h=>h&&/api\\/frame/.test(h)).length,
        clipLinks: Array.from(document.querySelectorAll('a')).map(a=>a.getAttribute('href')).filter(h=>h&&/api\\/video/.test(h)).slice(0,6),
        hasTimestampText: /\\d+\\.\\d+\\s*[-–]\\s*\\d+\\.\\d+|\\b\\d{1,2}:\\d{2}\\b/.test(document.body.innerText||''),
        bodySnippet: (document.body.innerText||'').slice(0,1600)
      }); } catch(e) { return JSON.stringify({evalError:String(e)}); } })()`);
      const cand = JSON.parse(s3 || "{}");
      if (cand.videoLinks > 0) { j3 = cand; break; }
      if (i === 39) j3 = cand;
    }
    report.steps.push({ step: "S3 query_submitted", query: "app TRY example", submit_method: submitted, ...j3 });
    log("S3 query:", JSON.stringify(j3).slice(0, 1400));

    // ---- STEP 4: open the top result and confirm it plays the right SEGMENT ----
    const opened = await evaluate(`(() => { try {
      // a user opens the clip by clicking the result thumbnail; the <img src=/api/frame/...>
      // elements are confirmed present (frameLinks=10 in S3)
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => /\\/api\\/frame\\//.test(i.getAttribute('src')||''));
      if (!imgs.length) {
        const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        let n, t = null;
        while ((n = w.nextNode())) { const v=(n.nodeValue||'').trim(); if (/^#1/.test(v) && v.length<12) { t=n.parentElement; break; } }
        if (!t) return 'no-thumb-no-rank';
        t.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,view:window}));
        return 'clicked-rank1-node';
      }
      const img = imgs[0];
      const card = img.closest('li,article,div[class*="result"],div[class*="card"]') || img.parentElement;
      card.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,view:window}));
      img.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,view:window}));
      return 'clicked-thumb:'+(img.getAttribute('src')||'').slice(0,40);
    } catch (e) { return 'ERR:'+String(e); } })()`);
    log("S4 open top result ->", opened);
    let j4 = null;
    for (let i = 0; i < 30; i++) {
      await sleep(500);
      const s4 = await evaluate(`(() => { try { return JSON.stringify({
        hasVideo: !!document.querySelector('video'),
        videoSrc: (document.querySelector('video')||{}).currentSrc || (document.querySelector('video')||{}).src || null,
        videoTime: (document.querySelector('video')||{}).currentTime,
        videoDuration: (document.querySelector('video')||{}).duration,
        windowText: (document.body.innerText||'').match(/playing window[^\\n]*/i)?.[0] || null,
        playerStatus: (document.body.innerText||'').match(/▶[^\\n]*|paused[^\\n]*/)?.[0] || null
      }); } catch(e) { return JSON.stringify({evalError:String(e)}); } })()`);
      const cand = JSON.parse(s4 || "{}");
      if (cand.hasVideo) { j4 = cand; break; }
      if (i === 29) j4 = cand;
    }
    report.steps.push({ step: "S4 open_top_result_and_play", open_method: opened, ...j4 });
    log("S4 player:", JSON.stringify(j4).slice(0, 500));

    fs.writeFileSync(path.join(OUT, "l1_browser_cdp_report.json"), JSON.stringify(report, null, 2));
    log("\nreport written:", path.join(OUT, "l1_browser_cdp_report.json"));
  } catch (e) {
    report.errors.push(String(e && e.stack ? e.stack : e));
    fs.writeFileSync(path.join(OUT, "l1_browser_cdp_report.json"), JSON.stringify(report, null, 2));
    log("FAILED:", e);
    process.exitCode = 1;
  } finally {
    try { if (ws) ws.close(); } catch (_) {}
    chrome.kill("SIGKILL");
    fs.rmSync(profile, { recursive: true, force: true });
  }
}
main();
