// Inline after the save-group marker and before the game starts.
// capture() returns one stable, synchronous view of all slots and shared state.
globalThis.openBitendoSlots = async function openBitendoSlots({
  slotCount, validateGroup, restore, capture, localKey, readLegacy
}) {
  const bridge = globalThis.bitendoSaveGroup;
  const object = value => value !== null && typeof value === 'object' && !Array.isArray(value);
  const encoder = new TextEncoder();
  function check(group) {
    if (!object(group) || group.format !== 'bitendo.slots/1' || Object.keys(group).length !== 3 ||
        !Number.isSafeInteger(slotCount) || slotCount < 1 ||
        !Array.isArray(group.slots) || group.slots.length !== slotCount ||
        !Array.from(group.slots).every(slot => slot === null || object(slot)) ||
        !object(group.shared) || validateGroup(group) !== true) throw Error('INVALID_SAVE');
    return group;
  }
  function snapshot() {
    const {slots, shared} = capture();
    const data = JSON.stringify(check({format:'bitendo.slots/1', slots, shared}));
    if (encoder.encode(data).length > 262144) throw Error('QUOTA');
    check(JSON.parse(data));
    return data;
  }

  // An empty platform save never inherits another player's local progress.
  let group = null, storage = null;
  if (bridge) {
    if (bridge.seed !== null) group = check(JSON.parse(bridge.seed));
  } else {
    if (typeof localKey !== 'string' || !localKey) throw Error('MISSING_LOCAL_KEY');
    try {
      storage = globalThis.localStorage;
      const raw = storage.getItem(localKey);
      if (raw !== null) group = check(JSON.parse(raw));
      else if (readLegacy) {
        const legacy = await readLegacy();
        if (legacy !== null) group = check({format:'bitendo.slots/1', ...legacy});
      }
    } catch (error) {
      if (error.name !== 'SecurityError') throw error;
      storage = null; // Opaque preview or blocked storage: play without writing.
    }
  }
  await restore(group);
  const send = bridge?.ready(snapshot);
  return {
    mode: bridge ? 'platform' : storage ? 'local' : 'temporary',
    save() {
      if (!send && !storage) throw Error('NO_STORAGE');
      const data = snapshot();
      if (send) send(data);
      else storage.setItem(localKey, data);
    },
    // For a player to migrate from the original site using My Saves → Import.
    async exportFile(workId) {
      if (!/^[a-z0-9-]+$/.test(workId)) throw Error('INVALID_WORK');
      const record = {schemaVersion:1, payload:JSON.parse(snapshot())};
      const file = {formatVersion:1, workId, record};
      const hash = await crypto.subtle.digest('SHA-256', encoder.encode(JSON.stringify(file)));
      file.checksum = Array.from(new Uint8Array(hash), n=>n.toString(16).padStart(2,'0')).join('');
      return new Blob([JSON.stringify(file)], {type:'application/json'});
    }
  };
};
