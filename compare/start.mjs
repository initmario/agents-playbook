// Figure · ¿Cómo convierte un agente un plan en un cambio comprobado?
// Una calculadora de cinta imprime la acción y la comprobación debajo del plan.
// Base: 4 patas de dos piezas, caja, junta, 4 tornillos y rejillas.
// Impresora: 2 tapas, 2 guías, cortador, cinta, 2 soportes y rueda de avance.
// Teclado: bandeja, 18 teclas con vástagos, espaciadora y tecla de ejecución.
import * as k from "../.agents/skills/anatomy/kit/iso-kit.mjs";
import { machine, line, repeat } from "./machine.mjs";

export function start() {
  const body = { x: -80, y: -63, w: 160, d: 132, r: 9 };
  const { P, top, right, front, box, round, chassis, render } = machine(body,
    [[-39,-32,133], [39,-32,133], [-80,-63,50], [80,69,23]], { azimuth: 53, elevation: 28 }, [0,0,27]);

  chassis(23,
    right(80, repeat(21, i => `<rect x="${8-i*2.8}" y="-20" width="1.3" height="7" rx=".65" fill="currentColor"/>`))
    + front(69, `<rect x="-66" y="-20" width="24" height="7" rx="1.5" class="iso-line"/>
      <path fill="currentColor" d="M-63-18h3v3h-3zM-58-18h3v3h-3zM-53-18h8v3h-8z"/>
      <rect x="36" y="-19" width="27" height="4.5" rx="2" fill="var(--anatomy-shade-0)"/>`));

  // The paper travels between the two halves of the printer. Its lower edge
  // stays behind the cutter even at full extension.
  box("back", -45,-55,23, 90,22,31, 2, { bevel: .9,
    detail: top(54, repeat(6, i => `<rect x="-37" y="${-51+i*2.6}" width="74" height="1.2" rx=".6" fill="var(--anatomy-lo)"/>`)) });
  box("receipt", -39,-33,23, 78,1,83, .15, { moving: true, tone: "hi",
    detail: front(-32, `
      <g fill="currentColor">
        ${repeat(2, i => repeat(11, j => `<circle cx="${i ? 35 : -35}" cy="${-101+j*6}" r=".95"/>`))}
        <path d="M-28-99h20v2h-20zm31 0h25v2H3z"/>
        <path d="M-28-91h11v11h-11z" fill="none" stroke="currentColor"/>
        <path d="M-26-86l3 3 5-6" fill="none" stroke="currentColor" stroke-width="1.8"/>
        <path d="M-11-90h38v2.2h-38zm0 5h25v2h-25z"/>
        <path d="M-28-72l4 4-4 4m5 0h6" stroke="currentColor" fill="none" stroke-width="2"/>
        <path d="M-11-72h31v2h-31zm0 5h38v2h-38z"/>
        <rect x="-29" y="-56" width="58" height="17" rx="2"/>
        <path d="M-22-48l3 3 6-6m7 3h26" fill="none" stroke="var(--paper)" stroke-width="2.6"/>
      </g>
      ${line("M-31-94H31M-31-77H31M-31-60H31", "lo", true)}
    `) });
  box("cutter", -45,-32,23, 90,18,31, 2, { bevel: .9,
    detail: top(54, `<rect x="-40" y="-31" width="80" height="3" rx="1" fill="currentColor"/>`
      + repeat(35, i => `<path fill="var(--anatomy-mid)" d="M${-38+i*2.2}-28l1 2 1-2z"/>`))
      + front(-14, `<rect x="-38" y="-48" width="76" height="17" rx="2.2" fill="var(--anatomy-shade-3)" stroke="currentColor"/>
        <g fill="currentColor">${repeat(10, i => `<rect x="${-33+i*4.2}" y="-42" width="2.1" height="6" rx=".6"/>`)}
        <path d="M20-40l4 4 7-8" fill="none" stroke="currentColor" stroke-width="2.3" data-fade="" data-range=".7 1"/></g>`) });
  for (const x of [-70,45]) {
    const lid = { x, y: -55, w: 25, d: 41, r: 4 };
    box("end-cap", x,-55,23, 25,41,31, 4, { bevel: 1,
      detail: line(k.sideSeam(lid, 29, P, 6)) + line(k.planOutline(k.insetPlan(lid, 3), 54, P))
        + front(-14, repeat(5,i => `<rect x="${x+5+i*3.3}" y="-48" width="1.6" height="13" rx=".8" fill="currentColor"/>`)) });
    const cx = x + 12.5;
    round("socket", cx,-34,54, 9,2);
    round("feed", cx,-34,56, 7.6,7, { bevel: .6,
      detail: line(k.knurl(cx,-34,7.6,56,63,42,P,0), "mid") + line(k.ring(cx,-34,5,63,P,32)) });
  }

  box("keybed", -71,-7,23, 142,66,2, 4, { bevel: .5, tone: "lo" });
  const rows = [["↶","/","<",">","{","}","·","+"],["1","2","3","4","5","6","7","8"],["−","=","","↵"]];
  rows.forEach((row,j) => {
    let x = -66;
    row.forEach((glyph,i) => {
      const w = j < 2 || i < 2 ? 14.5 : i === 2 ? 65.5 : 31.5;
      const y = -2+j*19;
      const lit = glyph === "↵";
      box("switch", x+2,y+2,25, w-4,12,2, 1, { tone: "lo" });
      box("key", x,y,27, w,16,5, 2, { bevel: .75, lit,
        detail: top(32, `<text x="${x+w/2}" y="${y+10.3}" font-family="monospace" font-size="7" font-weight="600" text-anchor="middle" fill="${lit ? 'var(--paper)' : 'currentColor'}">${glyph === '<' ? '&lt;' : glyph}</text>`) });
      x += w + 2.5;
    });
  });
  return render("Una calculadora imprime el plan, la acción y una marca de verificación en la misma cinta.");
}
