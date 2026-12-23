import { useEffect, useState } from "react";
import { TABS } from "../components/TopBar";
import { Page, useApp } from "../store/app";

/* ---------------------------------------------------------------------------
   Navigation « console » : flèches du clavier et manette (API Gamepad).
   - Flèches : déplacent le focus vers la touche la plus proche dans cette direction
     (sauf dans un champ de texte, une liste ouverte, ou les écrans qui se servent des flèches
     pour la lecture : Lecteur, Découper, Sous-titres).
   - Ctrl + Tab / Ctrl + Maj + Tab, Ctrl + PgSuiv / PgPréc : onglet suivant / précédent (LB / RB).
   - Manette : croix ou stick gauche = déplacer, A = valider, B = retour (Échap), LB / RB = onglets.
   --------------------------------------------------------------------------- */

type Dir = "left" | "right" | "up" | "down";
const ARROWS: Record<string, Dir> = { ArrowLeft: "left", ArrowRight: "right", ArrowUp: "up", ArrowDown: "down" };
const MEDIA_PAGES: Page[] = ["player", "trim", "subtitles"];
const FOCUSABLE = 'button:not([disabled]), a[href], [tabindex]:not([tabindex="-1"]), input:not([disabled]):not([type="hidden"]), select:not([disabled]), textarea:not([disabled])';

function isTyping(el: Element | null): boolean {
  if (!el) return false;
  const h = el as HTMLElement;
  if (h.isContentEditable) return true;
  if (h.tagName === "TEXTAREA" || h.tagName === "SELECT") return true;
  if (h.tagName === "INPUT") {
    const type = (h as HTMLInputElement).type;
    return !["button", "checkbox", "radio", "submit", "reset"].includes(type);
  }
  return false;
}

function visible(el: HTMLElement): boolean {
  if (el.closest(".hidden, [hidden], [aria-hidden='true']")) return false;
  const r = el.getBoundingClientRect();
  return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 && r.top < innerHeight && r.left < innerWidth;
}

/** The area navigation stays in: the open dialog if there is one, else the whole app. */
function scope(): HTMLElement | null {
  const modals = document.querySelectorAll<HTMLElement>(".modal");
  if (modals.length) return modals[modals.length - 1];
  return document.querySelector<HTMLElement>(".app");
}

export function moveFocus(dir: Dir): boolean {
  const root = scope();
  if (!root) return false;
  const all = [...root.querySelectorAll<HTMLElement>(FOCUSABLE)].filter(visible);
  if (!all.length) return false;
  const cur = document.activeElement as HTMLElement | null;
  if (!cur || cur === document.body || !root.contains(cur)) {
    const first = all.find((e) => e.closest(".page")) ?? all[0];
    first.focus();
    return true;
  }
  const a = cur.getBoundingClientRect();
  const ax = a.left + a.width / 2;
  const ay = a.top + a.height / 2;
  let best: HTMLElement | null = null;
  let bestScore = Infinity;
  for (const el of all) {
    if (el === cur || cur.contains(el)) continue;
    const r = el.getBoundingClientRect();
    const bx = r.left + r.width / 2;
    const by = r.top + r.height / 2;
    const dx = bx - ax;
    const dy = by - ay;
    let main: number;
    let side: number;
    if (dir === "right") { if (r.left < a.right - 2 && dx <= 4) continue; main = Math.max(0, r.left - a.right); side = Math.abs(dy); }
    else if (dir === "left") { if (r.right > a.left + 2 && dx >= -4) continue; main = Math.max(0, a.left - r.right); side = Math.abs(dy); }
    else if (dir === "down") { if (r.top < a.bottom - 2 && dy <= 4) continue; main = Math.max(0, r.top - a.bottom); side = Math.abs(dx); }
    else { if (r.bottom > a.top + 2 && dy >= -4) continue; main = Math.max(0, a.top - r.bottom); side = Math.abs(dx); }
    const score = main + side * 2.2;
    if (score < bestScore) { bestScore = score; best = el; }
  }
  if (!best) return false;
  best.focus({ preventScroll: true });
  best.scrollIntoView({ block: "nearest", inline: "nearest" });
  return true;
}

function cycleTab(step: number) {
  const { page, setPage } = useApp.getState();
  const ids = TABS.map((t) => t.id);
  const i = ids.indexOf(page);
  const next = ids[((i < 0 ? 0 : i) + step + ids.length) % ids.length];
  setPage(next);
}

function pressEscape() {
  const target = (document.activeElement as HTMLElement | null) ?? document.body;
  target.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", code: "Escape", bubbles: true, cancelable: true }));
}

const PAD = { a: 0, b: 1, lb: 4, rb: 5, up: 12, down: 13, left: 14, right: 15 } as const;

/** Keyboard arrows + gamepad. Returns true while a gamepad is connected (for the hints bar). */
export function useConsoleNav(): boolean {
  const [pad, setPad] = useState(false);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.ctrlKey && !e.altKey && (e.key === "Tab" || e.key === "PageDown" || e.key === "PageUp")) {
        e.preventDefault();
        cycleTab(e.key === "PageUp" || (e.key === "Tab" && e.shiftKey) ? -1 : 1);
        return;
      }
      const dir = ARROWS[e.key];
      if (!dir || e.defaultPrevented || e.ctrlKey || e.altKey || e.metaKey || e.shiftKey) return;
      document.documentElement.classList.remove("pad-nav");
      const el = document.activeElement;
      if (isTyping(el)) return;
      if (el && (el as HTMLElement).closest(".select-menu, .compare, [role='slider'], [role='listbox'], .timeline, .player, .trim-stage")) return;
      if (MEDIA_PAGES.includes(useApp.getState().page) && !document.querySelector(".modal")) return;
      if (el && (el as HTMLInputElement).type === "range") return;
      if (moveFocus(dir)) e.preventDefault();
    };
    window.addEventListener("keydown", onKey);
    const onMouse = () => document.documentElement.classList.remove("pad-nav");
    window.addEventListener("mousedown", onMouse);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener("mousedown", onMouse);
    };
  }, []);

  useEffect(() => {
    let raf = 0;
    let prev: Record<number, boolean> = {};
    let held: { dir: Dir; next: number } | null = null;
    let away = false;
    const loop = (now: number) => {
      const gps = navigator.getGamepads ? [...navigator.getGamepads()].filter((g): g is Gamepad => !!g) : [];
      if (!gps.length) {
        raf = 0;
        return;
      }
      const cur: Record<number, boolean> = {};
      for (const g of gps) g.buttons.forEach((b, i) => { if (b.pressed) cur[i] = true; });
      const g = gps[0];
      const sx = g.axes[0] ?? 0;
      const sy = g.axes[1] ?? 0;
      const dir: Dir | null =
        cur[PAD.left] || sx < -0.55 ? "left" : cur[PAD.right] || sx > 0.55 ? "right" : cur[PAD.up] || sy < -0.55 ? "up" : cur[PAD.down] || sy > 0.55 ? "down" : null;
      // The Gamepad API keeps reporting while another window (a game) is in front: ignore it then, and on
      // return wait until everything is released, so a button held in the game does nothing here.
      if (document.hidden || !document.hasFocus()) away = true;
      else if (away && !dir && !Object.keys(cur).length) away = false;
      if (away) {
        held = null;
        prev = cur;
        raf = requestAnimationFrame(loop);
        return;
      }
      const pressed = (i: number) => cur[i] && !prev[i];
      const any = Object.keys(cur).length > 0 || dir;
      if (any) document.documentElement.classList.add("pad-nav");
      if (dir) {
        if (!held || held.dir !== dir) { moveFocus(dir); held = { dir, next: now + 380 }; }
        else if (now >= held.next) { moveFocus(dir); held.next = now + 120; }
      } else held = null;
      if (pressed(PAD.a)) {
        const el = document.activeElement as HTMLElement | null;
        if (el && el !== document.body) el.click();
        else moveFocus("down");
      }
      if (pressed(PAD.b)) pressEscape();
      if (pressed(PAD.lb)) cycleTab(-1);
      if (pressed(PAD.rb)) cycleTab(1);
      prev = cur;
      raf = requestAnimationFrame(loop);
    };
    const start = () => {
      setPad(true);
      if (!raf) raf = requestAnimationFrame(loop);
    };
    const stop = () => {
      const left = navigator.getGamepads ? [...navigator.getGamepads()].some(Boolean) : false;
      setPad(left);
    };
    window.addEventListener("gamepadconnected", start);
    window.addEventListener("gamepaddisconnected", stop);
    if (navigator.getGamepads && [...navigator.getGamepads()].some(Boolean)) start();
    return () => {
      window.removeEventListener("gamepadconnected", start);
      window.removeEventListener("gamepaddisconnected", stop);
      cancelAnimationFrame(raf);
    };
  }, []);

  return pad;
}
