// Figure · ¿Cómo prueba el agente la app con una skill y guarda evidencia?
// En un banco de ensayo la sonda pulsa la pantalla y el registrador captura el resultado.
// Base: 4 patas dobles, caja, tornillos, rieles, 4 topes y regleta graduada.
// Sujeción: placas de anclaje, montante, guía, patín, brazo, carro y perilla.
// Prueba: teléfono con cristal, pulsador de contacto, 3 casquillos y punta.
// Registro: pantalla de captura, marco, 3 testigos y tecla de control.
import * as k from "../.agents/skills/anatomy/kit/iso-kit.mjs";
import { line, machine, repeat } from "./machine.mjs";

export function verify() {
  const base = { x: -122, y: -67, w: 244, d: 136, r: 8 };
  const { P, top, right, front, box, round, bolts, chassis, render } = machine(base,
    [[-110,-4,147],[8,14,130],[114,-54,79],[122,69,19]],
    { azimuth: 54, elevation: 32 }, [0,0,32]);

  chassis(19,
    front(69, `<rect x="-97" y="-16.5" width="31" height="4.5" rx="2" fill="var(--anatomy-mid)"/>
      ${repeat(17, i => `<rect x="${39+i*3.6}" y="-17" width="1.7" height="5.5" rx=".8" fill="currentColor"/>`)}`)
    + right(122, repeat(2, i => `<rect x="${i*21}" y="-17" width="16" height="5.5" rx="1" fill="currentColor"/>`)));

  // Guide rail with stops at both ends. The carriage rides its right face.
  const shoe = { x: -112, y: -9, w: 36, d: 46, r: 3 };
  box("anchor", shoe.x,shoe.y,19, shoe.w,shoe.d,6,3, { detail: bolts(shoe,25,5), bevel: .7 });
  box("column", -106,0,25, 18,28,117,2, { bevel: .8,
    detail: front(28, line("M-102-25v-117m10 0v117") +
      repeat(22, i => `<rect x="-102" y="${-32-i*5}" width="${i % 4 ? 4 : 8}" height=".8" fill="currentColor"/>`)) });
  box("track", -88,6,25, 5,16,117,1, { detail: right(-83, line("M-18-25v-117m8 0v117")) });
  for (const z of [25,135]) {
    box("stop", -83,4,z, 6,20,7,1, { detail: line(k.ring(-80,14,1.7,z+7,P,16)) });
  }
  box("cap", -109,-3,142, 28,34,5,3, { bevel: .7,
    detail: bolts({x:-109,y:-3,w:28,d:34},147,5) + line(k.ring(-95,14,6,147,P)) });

  // Sliding head and contact point. At rest the tip is exactly on the glass.
  const moving = { moving: true, tone: "hi", bevel: .6 };
  const slide = { x: -83, y: -3, w: 13, d: 34, r: 2 };
  box("slide", slide.x,slide.y,65, slide.w,slide.d,27,slide.r, { ...moving,
    detail: line(k.sideSeam(slide, 71, P, 3) + k.sideSeam(slide, 86, P, 3)) });
  box("arm", -70,6,74, 62,16,13,1.5, { ...moving,
    detail: front(22, `<rect x="-65" y="-83.5" width="52" height="6" rx="3" class="iso-line"/>`)
      + top(87, line("M-63 10h48v8h-48z")
        + repeat(12, i => `<rect x="${-61+i*4}" y="11.5" width="1.7" height="5" rx=".7" fill="var(--anatomy-mid)"/>`)) });
  box("head", -8,-2,69, 32,32,22,4, { ...moving,
    detail: bolts({x:-8,y:-2,w:32,d:32},91,5) + front(30, `<circle cx="8" cy="-80" r="4" fill="currentColor"/>`) });
  round("dial-mount", 8,14,91, 10,3,moving);
  round("dial", 8,14,94, 8,8, { ...moving,
    detail: line(k.knurl(8,14,8,94,102,42,P,0), "mid") + line(k.ring(8,14,5,102,P,32)) });
  round("barrel", 8,14,55, 11,14, { ...moving,
    detail: line(k.sideArc(8,14,11,58,P) + k.sideArc(8,14,11,61,P)) });
  round("chuck", 8,14,49, 8,6, { ...moving, lit: true });
  round("stylus", 8,14,34, 3.5,15,moving);
  round("tip", 8,14,31, 5,3, { ...moving, lit: true });

  // Sliding phone cradle, clamps and screen.
  for (const x of [-55,21]) {
    box("rail", x,-48,19, 11,98,4,1, { detail: line(k.planOutline({x:x+3,y:-45,w:5,d:92,r:1},23,P)) });
    for (const y of [-43,41]) {
      box("clamp", x-2,y,23, 15,7,8,1, { bevel: .6 });
      round("locknut", x+5.5,y+3.5,31, 3,2,{ detail: line(k.ring(x+5.5,y+3.5,1.5,33,P,16)) });
    }
  }
  box("phone", -69,-36,23, 124,77,7,8, { tone: "hi", bevel: 1,
    detail: line(k.sideSeam({x:-69,y:-36,w:124,d:77,r:8},26,P,6))
      + front(41, '<rect x="-45" y="-27.5" width="20" height="2.5" rx="1" fill="currentColor"/>') });
  const app = `<rect x="-59" y="-28" width="108" height="61" rx="4" fill="var(--anatomy-top)" stroke="currentColor"/>
    <rect x="-54" y="-23" width="98" height="5" rx="1" fill="var(--anatomy-shade-0)"/>
    <g fill="currentColor"><circle cx="-50" cy="-20.5" r="1.3"/><circle cx="-45" cy="-20.5" r="1.3"/>
    <rect x="-52" y="-11" width="28" height="35" rx="3" fill="var(--anatomy-shade-2)"/>
    <path d="M-49 19l9-15 6 8 3-3 5 10Z"/><circle cx="-32" cy="-4" r="3"/>
    <path d="M-15-10h47v2.5h-47zm0 6h33v2h-33z"/>
    <rect x="-15" y="5" width="46" height="18" rx="4"/>
    <path d="M1 14h14m-6-5 6 5-6 5" fill="none" stroke="var(--paper)" stroke-width="2"/>
    </g>`;
  box("glass", -67,-34,30, 120,73,1,6, { tone: "hi",
    detail: top(31, app + '<rect x="-64" y="-6" width="2.5" height="15" rx="1" fill="currentColor"/>') });
  const tick = k.topTicks(-65,55,2.5,5,54,20,[1.6,3.8],P);
  box("scale", -69,54,19, 129,7,1,1, { detail: line(tick.minor) + line(tick.major, "hi") });

  // The monitor shows a capture only after the stylus has made contact.
  box("recorder-foot", 43,-55,19, 67,18,5,2, { bevel: .6 });
  box("recorder", 41,-54,24, 71,16,57,3, { bevel: 1,
    detail: front(-38, `<rect x="45" y="-77" width="63" height="43" rx="3" fill="var(--anatomy-shade-1)" stroke="currentColor"/>
      <rect x="48" y="-74" width="57" height="37" rx="2" fill="var(--anatomy-paper)" stroke="currentColor"/>
      <g data-fade="" data-range=".99 .94">
        <path d="M64-60h7l3-4h6l3 4h6v14H64z" fill="currentColor"/>
        <circle cx="76.5" cy="-53" r="4.5" fill="var(--paper)"/>
      </g>
      <g data-fade="" data-range=".99 1" transform="translate(79 -57) scale(.49)">${app}</g>
      <circle cx="51" cy="-29" r="1.6" fill="currentColor"/>
      ${line("M60-30h18M60-28h10", "lo", true)}`)
    + right(112, repeat(3, i => `<rect x="${42+i*3.5}" y="-73" width="1.4" height="33" rx=".6" fill="currentColor"/>`)) });
  box("console", 72,-23,19, 35,75,6,3, { bevel: 1, detail: bolts({x:72,y:-23,w:35,d:75},25,5) });
  for (let i=0; i<3; i++) {
    round("lamp", 79+i*10.5,-7,25, 3,2, { detail: top(27,
      `<circle cx="${79+i*10.5}" cy="-7" r="2.6" fill="currentColor" data-fade="" data-range="${i*.42} ${i*.42+.16}"/>`) });
  }
  round("switch-mount", 89,23,25, 13,4);
  round("switch", 89,23,29, 10,5, { bevel: .7, detail: top(34,
    `<path d="M86 18l9 5-9 5z" fill="currentColor" data-fade="" data-range=".99 .94"/>
    <path d="M83 23l4 4 8-8" stroke="currentColor" stroke-width="2.8" fill="none" data-fade="" data-range=".99 1"/>`) });
  return render("La sonda pulsa el botón de la app. El monitor guarda una captura al tocar la pantalla.", "1 0");
}
