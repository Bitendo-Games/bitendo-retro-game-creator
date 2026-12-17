import test from 'node:test';
import assert from 'node:assert/strict';
import '../skills/bitendo-retro-game-creator/assets/save-group.js';

function game() {
  const slots=[{level:1},null,{level:3}];
  const initial={slots,shared:{stars:2}};
  let state;
  const options={
    localKey:'game.group',slotCount:3,validateGroup:p=>Number.isSafeInteger(p.shared.stars),
    capture:()=>state,restore:group=>{state=group??{slots:[null,null,null],shared:{stars:0}};},
    readLegacy:()=>initial
  };
  return {initial,options,get state(){return state;}};
}
test('local group migrates once, persists empty slots and exports a checksummed file',async t=>{
  const cache=new Map([['unrelated','private']]);
  const original=Object.getOwnPropertyDescriptor(globalThis,'localStorage');
  Object.defineProperty(globalThis,'localStorage',{configurable:true,value:{
    getItem:k=>cache.get(k)??null,setItem:(k,v)=>cache.set(k,v)
  }});
  t.after(()=>{if(original)Object.defineProperty(globalThis,'localStorage',original);else delete globalThis.localStorage;});
  const a=game(),api=await openBitendoSlots(a.options);
  assert.equal(api.mode,'local');
  assert.deepEqual(a.state.slots,a.initial.slots);
  a.state.slots[0]=null;
  api.save();
  const b=game();
  await openBitendoSlots(b.options);
  assert.deepEqual(b.state.slots,[null,null,{level:3}]);
  const file=await api.exportFile('demo');
  const {checksum,...data}=JSON.parse(await file.text());
  const bytes=new TextEncoder().encode(JSON.stringify(data));
  assert.equal(checksum,Buffer.from(await crypto.subtle.digest('SHA-256',bytes)).toString('hex'));
  assert.deepEqual(data.record.payload,b.state);
  assert.ok(!(await file.text()).includes('private'));
  cache.set('game.group','{');
  await assert.rejects(openBitendoSlots(game().options));
  assert.equal(cache.get('game.group'),'{');
});
test('platform captures stable groups and never falls back to local progress',async t=>{
  let manual;
  const writes=[];
  globalThis.bitendoSaveGroup={seed:null,ready(fn){manual=fn;return data=>writes.push(data);}};
  t.after(()=>{delete globalThis.bitendoSaveGroup;});
  const a=game(),api=await openBitendoSlots(a.options);
  assert.deepEqual(a.state.slots,[null,null,null]);
  assert.equal(writes.length,0);
  a.state.slots[2]={level:5};
  api.save();
  a.state.slots[2].level=6;
  assert.equal(JSON.parse(writes[0]).slots[2].level,5);
  assert.equal(JSON.parse(manual()).slots[2].level,6);
  delete a.state.slots[0];
  assert.throws(()=>api.save(),/INVALID_SAVE/);
  a.state.slots[0]={name:'猫'.repeat(90000)};
  assert.throws(()=>api.save(),/QUOTA/);
  assert.equal(writes.length,1);
  globalThis.bitendoSaveGroup.seed=writes[0];
  const b=game();
  await openBitendoSlots(b.options);
  assert.deepEqual(b.state.slots,[null,null,{level:5}]);
  globalThis.bitendoSaveGroup.seed='{}';
  await assert.rejects(openBitendoSlots(game().options),/INVALID_SAVE/);
});
