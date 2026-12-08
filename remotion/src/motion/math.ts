export const clamp = (value: number, min = 0, max = 1): number => Math.min(max, Math.max(min, value));
export const lerp = (a: number, b: number, t: number): number => a + (b - a) * clamp(t);
export const smoothstep = (t: number): number => {const x = clamp(t); return x * x * (3 - 2 * x);};
export const wave = (frame: number, fps: number, hz: number, phase = 0): number => Math.sin((frame / fps) * Math.PI * 2 * hz + phase);
export const pulse = (frame: number, fps: number, start: number, duration: number): number => {const t = (frame / fps - start) / duration; return t < 0 || t > 1 ? 0 : Math.sin(Math.PI * t);};
