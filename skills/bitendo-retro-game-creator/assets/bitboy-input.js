// Runs inside a submitted game's sandbox. Never evaluate commands sent by the host.
(() => {
  if(window.parent===window)return;
  // In production the isolated player wraps this game one level below the site.
  const host=parent===top?parent:parent.parent;
  const config=JSON.parse(document.getElementById('bitboy-controls').textContent);
  const pressed=new Set();
  const bindings={up:'ArrowUp',down:'ArrowDown',left:'ArrowLeft',right:'ArrowRight',...config.keys};
  let active=false,paused=false;
  function keyChange(key,down) {
    if(pressed.has(key)===down)return;
    if(down)pressed.add(key);else pressed.delete(key);
    const event=new CustomEvent('bitboy:key',{detail:{key,down},cancelable:true});
    if(!window.dispatchEvent(event))return;
    const code=bindings[key];
    if(!code)return;
    const name=code==='Space'?' ':code==='ShiftLeft'?'Shift':code.replace(/^Key/,'').replace(/^Digit/,'');
    window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key:name,bubbles:true,cancelable:true}));
  }
  function release(){for(const key of [...pressed])keyChange(key,false);}
  window.addEventListener('message',e=>{
    if(e.source!==host)return;
    const data=e.data;
    if(data?.type==='bitboy:probe'){
      announce();
    } else if(data?.type==='bitboy:state'){
      active=data.active;paused=data.paused;
      if(!active||paused)release();
      document.documentElement.classList.toggle('bitboy',active);
      window.dispatchEvent(new CustomEvent('bitboy:state',{detail:{active,paused}}));
    } else if(data?.type==='bitboy:key' && active && !paused){
      keyChange(data.key,data.down);
    }
  });
  function announce(){host.postMessage({type:'bitboy:available',controls:config.controls},'*');}
  window.addEventListener('blur',release);
  announce();
})();
