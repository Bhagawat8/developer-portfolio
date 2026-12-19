import { useEffect, useRef, useState } from "react";

// A torus knot with a tube following its tangent. Project its rings into 2D,
// then paint the far side first to make the intersections readable.
type Vec = [number, number, number];
const point = (t: number): Vec => [
  (1.46 + 0.56 * Math.cos(3 * t)) * Math.cos(2 * t),
  (1.46 + 0.56 * Math.cos(3 * t)) * Math.sin(2 * t),
  0.85 * Math.sin(3 * t),
];
const cross = (a: Vec, b: Vec): Vec => [
  a[1] * b[2] - a[2] * b[1],
  a[2] * b[0] - a[0] * b[2],
  a[0] * b[1] - a[1] * b[0],
];
const unit = (v: Vec): Vec => {
  const n = Math.hypot(...v);
  return [v[0] / n, v[1] / n, v[2] / n];
};
const rings = Array.from({ length: 160 }, (_, i) => {
  const t = (2 * Math.PI * i) / 160,
    p = point(t),
    q = point(t + 0.001);
  const tangent = unit([q[0] - p[0], q[1] - p[1], q[2] - p[2]]);
  const a = unit(cross(tangent, [0, 0, 1])),
    b = cross(tangent, a);
  return Array.from({ length: 26 }, (_, j): Vec => {
    const s = (2 * Math.PI * j) / 26;
    return p.map(
      (v, k) => v + 0.4 * (a[k] * Math.cos(s) + b[k] * Math.sin(s)),
    ) as Vec;
  });
});

export default function Surface() {
  const ref = useRef<HTMLCanvasElement>(null);
  const [angle, setAngle] = useState(28);
  useEffect(() => {
    const canvas = ref.current!;
    function draw() {
      const ctx = canvas.getContext("2d");
      if (!ctx) return;
      const w = canvas.clientWidth,
        h = canvas.clientHeight;
      const dpr = Math.min(devicePixelRatio, 2);
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.scale(dpr, dpr);
      const rotation = (angle * Math.PI) / 180;
      const scale = Math.min(w * 0.19, (h - 84) * 0.2);
      const projected = rings.map((ring) =>
        ring.map(([x, y, z]) => {
          const a = x * Math.cos(rotation) - y * Math.sin(rotation);
          const b = x * Math.sin(rotation) + y * Math.cos(rotation);
          const depth = b * 0.53 + z * 0.85;
          return [
            w * 0.5 + scale * a,
            h * 0.51 + scale * (b * 0.85 - z * 0.53),
            depth,
          ];
        }),
      );
      const faces = projected
        .flatMap((ring, i) =>
          ring.map((p, j) => {
            const next = projected[(i + 1) % rings.length],
              k = (j + 1) % ring.length;
            const corners = [p, next[j], next[k], ring[k]];
            return {
              corners,
              depth: corners.reduce((v, c) => v + c[2], 0) / 4,
            };
          }),
        )
        .sort((a, b) => a.depth - b.depth);
      ctx.lineWidth = 0.65;
      for (const { corners, depth } of faces) {
        const light = Math.min(0.95, Math.max(0.38, 0.68 + depth * 0.15));
        ctx.fillStyle = "#5833c8";
        ctx.strokeStyle = "rgba(255,231,186," + light + ")";
        ctx.beginPath();
        corners.forEach(([x, y], i) =>
          i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y),
        );
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
      }
    }
    const observer = new ResizeObserver(draw);
    observer.observe(canvas);
    draw();
    return () => observer.disconnect();
  }, [angle]);
  return (
    <figure className="surface">
      <div className="surface-head">
        <span className="crosshair">⌖</span> Parametric study
      </div>
      <canvas
        ref={ref}
        role="img"
        aria-label="A three-dimensional knotted tube drawn as a gold wireframe on violet."
      />
      <figcaption>
        <label htmlFor="rotation">Rotate form</label>
        <input
          id="rotation"
          type="range"
          min="0"
          max="180"
          step="2"
          value={angle}
          onChange={(e) => setAngle(Number(e.target.value))}
        />
        <output htmlFor="rotation">{angle}°</output>
      </figcaption>
    </figure>
  );
}
