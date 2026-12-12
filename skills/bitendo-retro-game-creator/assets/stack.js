// Draw into a native-resolution Canvas. Each asset is {image,w,h,n,anchors?}.
// Positive yaw turns clockwise, +y is toward the player. Art units are pixels.
function stackRenderer(ctx, assets, {pitch=.48, ink='#38202c', limit=96}={}) {
  const cache=new Map()
  for(const [id,s] of Object.entries(assets)) {
    if(!Number.isInteger(s.n)||s.n<1||s.image.width!==s.n*s.w||s.image.height!==s.h)
      throw Error('Invalid slice dimensions for '+id)
  }
  const snap=a=>Math.round(a*120)/120
  function project([u,v,z],x,y,yaw=0,scale=1,lean=0) {
    const c=Math.cos(snap(yaw)), s=Math.sin(snap(yaw))
    return [x+scale*(u*c-v*s+lean*z),y+scale*((u*s+v*c)*pitch-z)]
  }
  function bake(id,yaw,lean) {
    const {image,w,h,n}=assets[id]
    const ox=Math.ceil(Math.hypot(w,h)/2+n*(Math.abs(lean)+.25))+3
    const oy=n+Math.ceil(ox*pitch)+2
    const make=()=>{
      const b=document.createElement('canvas')
      b.width=ox*2+1;b.height=oy+Math.ceil(ox*pitch)+4
      const g=b.getContext('2d',{willReadFrequently:true})
      g.imageSmoothingEnabled=false
      return g
    }
    const g=make(),shade=make()
    for(let z=0;z<n;z++) {
      for(const t of [g,shade]) {
        const shadow=t===shade
        t.setTransform(1,0,0,pitch,ox+.5+z*(lean+(shadow?.24:0)),oy+.5+(shadow?z*.1:-z))
        t.rotate(yaw)
        t.drawImage(image,z*w,0,w,h,-w/2,-h/2,w,h)
      }
    }
    const {width:W,height:H}=g.canvas
    for(const t of [g,shade]) {
      t.resetTransform()
      t.globalCompositeOperation='source-in'
      t.fillStyle=ink
      if(t===shade) t.fillRect(0,0,W,H)
      else {
        const o=make()
        for(const [i,j] of [[0,1],[0,-1],[1,0],[-1,0]])o.drawImage(g.canvas,i,j)
        o.globalCompositeOperation='source-in'
        o.fillStyle=ink;o.fillRect(0,0,W,H)
        g.globalCompositeOperation='destination-over';g.drawImage(o.canvas,0,0)
      }
    }
    return {sprite:g.canvas,shadow:shade.canvas,ox,oy}
  }
  return function draw(id,x,y,yaw=0,scale=1,lean=0,ground=y) {
    yaw=snap(yaw);lean=snap(lean)
    const key=[id,yaw,lean].join('/')
    if(!cache.has(key)) {
      if(cache.size>=limit) cache.delete(cache.keys().next().value)
      cache.set(key,bake(id,yaw,lean))
    }
    const {sprite,shadow,ox,oy}=cache.get(key)
    const blit=(b,Y)=>ctx.drawImage(b,Math.round(x-ox*scale),Math.round(Y-oy*scale),Math.round(b.width*scale),Math.round(b.height*scale))
    ctx.save();ctx.imageSmoothingEnabled=false
    if(ground!==null){ctx.globalAlpha*=.32;blit(shadow,ground+2)}
    ctx.globalAlpha=1;blit(sprite,y);ctx.restore()
    return name=>project(assets[id].anchors[name],x,y,yaw,scale,lean)
  }
}
