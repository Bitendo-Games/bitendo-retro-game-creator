// Positions in native art pixels, velocities in pixels/second, lifetimes in seconds.
function particleField(limit = 96) {
  const particles = []
  function burst(x, y, colors, count, speed, gravity = 145, lifetime = .48) {
    for (let i = 0; i < count && particles.length < limit; i++) {
      const angle = Math.random() * Math.PI
      const force = speed * (.45 + .55 * Math.random())
      particles.push({
        x, y, gravity, age: 0,
        vx: Math.cos(angle) * force,
        vy: -Math.sin(angle) * force,
        life: lifetime * (.62 + .38 * Math.random()),
        color: colors[i % colors.length]
      })
    }
  }
  function update(seconds) {
    for (let i = particles.length - 1; i >= 0; i--) {
      const p = particles[i]
      p.age += seconds
      if (p.age >= p.life) particles.splice(i, 1)
    }
  }
  function paint(ctx) {
    ctx.save()
    for (const p of particles) {
      const t = p.age
      const size = t < p.life * .6 ? 2 : 1
      ctx.fillStyle = p.color
      ctx.fillRect(Math.round(p.x + p.vx * t),
        Math.round(p.y + p.vy * t + .5 * p.gravity * t * t), size, size)
    }
    ctx.restore()
  }
  return {burst, update, paint, clear() { particles.length = 0 }}
}
