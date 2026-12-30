import * as k from "../.agents/skills/anatomy/kit/iso-kit.mjs";
import * as A from "../.agents/skills/anatomy/kit/audit.mjs";

export const repeat = (n, render) => Array.from({ length: n }, (_, i) => render(i)).join("");
export const group = (matrix, body) => `<g transform="${matrix}">${body}</g>`;
export const line = (d, tone = "lo", free = false) => k.lineSvg(d, { tone, free });

export function machine(base, limits, camera, travel) {
  const width = 600, height = 382;
  const P = k.fitProjection([...k.boxCorners(base, 0, 0), ...limits], width, height, { pad: 16, ...camera });
  const R = A.recorder(P, { order: ["carriage"] });
  const top = (z, body) => group(k.topMatrix([0, 0], z, P), body);
  const front = (y, body) => group(k.sideMatrix([0, y], 0, P, "left"), body);
  const right = (x, body) => group(k.sideMatrix([x, 0], 0, P, "right"), body);

  function put(name, at, paths, shape, { tone = "mid", lit, moving, detail = "" }) {
    const piece = moving ? "carriage" : "case";
    R.put({
      name, at, piece, move: moving ? travel : [0, 0, 0], shapes: [R.solid(shape)],
      svg: k.solidSvg(paths, { tone, lit, crease: tone === "lo" ? "faint" : "lo" }) + detail,
    });
  }

  function box(name, x, y, z, w, d, h, r, options = {}) {
    const plan = { x, y, w, d, r };
    const steps = r > 3 ? 6 : 3;
    const id = R.nameFor(name);
    put(id, [x + w / 2, y + d / 2, z + h / 2],
      k.slabOf(plan, z, h, P, steps, options.bevel),
      A.slab(plan, z, h, { name: id }, steps), options);
  }

  function round(name, x, y, z, radius, h, options = {}) {
    const id = R.nameFor(name);
    put(id, [x, y, z + h / 2], k.cylinder(x, y, radius, z, h, P, radius > 6 ? 40 : 24, options.bevel),
      A.cylinder(x, y, radius, z, h, { name: id, ground: z === 0 }), options);
  }

  function bolts(plan, z, inset = 6) {
    const corners = k.corners(plan, inset);
    return line(corners.map(([x,y]) => k.ring(x, y, 1.6, z, P, 16)).join(""), "mid")
      + k.dotsSvg(corners.map(([x,y]) => k.iso([x,y,z], P)), { size: .85 });
  }

  function chassis(height, detail) {
    for (const [x, y] of k.corners(base, 13)) {
      round("pad", x, y, 0, 7, 2, { tone: "lo" });
      round("foot", x, y, 2, 5.5, 4);
    }
    box("body", base.x, base.y, 6, base.w, base.d, height - 6, base.r, {
      bevel: 1.5,
      detail: line(k.sideSeam(base, 10, P, 6)) + line(k.planOutline(k.insetPlan(base, 3.5), height, P))
        + bolts(base, height, 7) + detail,
    });
  }

  function render(label, range = "0 1") {
    A.settle(R, P);
    A.auditOrExit(R, P);
    // These mechanisms slide inside a guide. Solve a single order valid throughout
    // the stroke from *all* measured overlaps, so the browser only translates parts.
    const fixed = A.orderKeys(R.items.map(item => ({ ...item, move: [0,0,0] })), R.settled.overlaps);
    if (fixed.cycles.length || fixed.dropped.length) throw Error("Motion needs dynamic sorting");
    const offset = k.axisVector(P, travel).map(n => n.toFixed(2)).join(" ");
    const parts = R.items.map((item, i) => ({ ...item, key: fixed.keys[i] })).sort((a,b) => a.key - b.key);
    return k.figureSvg({ width, height, label, body: [
      `<path class="iso-halo" d="${k.haloOf(k.insetPlan(base, 3), 0, 1, P)}"/>`,
      ...parts.map(item => item.piece === "carriage" ? `<g data-move="${offset}" data-range="${range}">${item.svg}</g>` : item.svg),
    ] });
  }
  return { P, top, front, right, box, round, bolts, chassis, render };
}
