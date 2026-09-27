const test = require('node:test');
const assert = require('node:assert/strict');
const { createReview } = require('../scripts/review/gallery.js');
const asset = overrides => ({ id:'one', title:'Newsletter', platform:'Email', path:'assets/news.md', revision:'v1', issues:[], manualCopyCheck:false, ...overrides });
const batch = overrides => ({ brand:'Example', batch:'Launch', storageKey:'example-launch', issues:[], assets:[asset()], ...overrides });
function storage() { const map = new Map(); return { getItem:key=>map.get(key), setItem:(key,value)=>map.set(key,value) }; }

test('review decisions and feedback persist after reload', () => {
  const data = batch(), store = storage();
  const review = createReview(data, store);
  assert.equal(review.set(data.assets[0], 'approved', 'Looks good', false), true);
  const restored = createReview(data, store);
  assert.equal(restored.get(data.assets[0]).status, 'approved');
  assert.equal(restored.get(data.assets[0]).note, 'Looks good');
});
test('changed assets need a fresh decision while unchanged assets keep theirs', () => {
  const data = batch({assets:[asset(), asset({id:'two'})]}), store = storage();
  const review = createReview(data, store);
  data.assets.forEach(item=>review.set(item,'approved','',false));
  const newer = batch({assets:[asset({revision:'v2'}), asset({id:'two'})]});
  const restored = createReview(newer, store);
  assert.equal(restored.get(newer.assets[0]).status,'pending');
  assert.equal(restored.get(newer.assets[1]).status,'approved');
  assert.equal(restored.changed,1);
});
test('brand and batch keys isolate review and reset', () => {
  const a = batch(), b = batch({storageKey:'other-batch'}), store = storage();
  const first = createReview(a,store), second = createReview(b,store);
  first.set(a.assets[0],'approved','',false);
  assert.equal(second.get(b.assets[0]).status,'pending');
  second.reset();
  assert.equal(createReview(a,store).get(a.assets[0]).status,'approved');
});
test('unreadable or blocked storage still permits decisions and exports', () => {
  const data = batch();
  for (const store of [{getItem:()=>'{bad',setItem:()=>{}}, {getItem:()=>{throw Error('blocked')},setItem:()=>{throw Error('blocked')}}]) {
    const warnings=[];
    const review = createReview(data,store,text=>warnings.push(text));
    assert.equal(review.set(data.assets[0],'revise','Shorter intro',false),true);
    assert.equal(review.receipt().decisions[0].note,'Shorter intro');
    assert.ok(warnings.length);
  }
});
test('punctuation failures block approval but permit revision feedback', () => {
  const data = batch({assets:[asset({issues:['em dash']})]}), review = createReview(data,storage());
  assert.equal(review.set(data.assets[0],'approved','',false),false);
  assert.equal(review.set(data.assets[0],'revise','Replace dash',false),true);
  assert.equal(review.get(data.assets[0]).status,'revise');
});
test('batch metadata failures also block approval', () => {
  const data = batch({issues:['Title: em dash']}), review = createReview(data,storage());
  assert.equal(review.set(data.assets[0],'approved','',false),false);
});
test('media requires explicit manual copy confirmation', () => {
  const data = batch({assets:[asset({manualCopyCheck:true})]}), review = createReview(data,storage());
  assert.equal(review.set(data.assets[0],'approved','',false),false);
  assert.equal(review.set(data.assets[0],'approved','',true),true);
});
test('invalid saved statuses and obsolete approval do not bypass checks', () => {
  const data = batch({assets:[asset({manualCopyCheck:true})]}), store = storage();
  for (const status of ['approved','scheduled','__proto__']) {
    store.setItem(data.storageKey,JSON.stringify({version:2,decisions:[{id:'one',revision:'v1',status}]}));
    assert.equal(createReview(data,store).get(data.assets[0]).status,'pending');
  }
});
test('receipts are local and contain exact version, brand, batch and notes', () => {
  const data = batch(), review = createReview(data,storage());
  review.set(data.assets[0],'rejected','Wrong audience',false);
  const receipt = review.receipt();
  assert.equal(receipt.review_only,true);
  assert.equal(receipt.brand,'Example');
  assert.equal(receipt.batch,'Launch');
  assert.equal(receipt.decisions[0].revision,'v1');
  assert.equal(receipt.decisions[0].path,'assets/news.md');
  assert.match(review.summary(),/Wrong audience/);
  assert.match(review.summary(),/No publishing or scheduling authorized/);
});
test('reset clears notes and decisions for this batch', () => {
  const data = batch(), review = createReview(data,storage());
  review.set(data.assets[0],'revise','Feedback',false); review.reset();
  assert.equal(review.get(data.assets[0]).status,'pending');
  assert.equal(review.get(data.assets[0]).note,'');
});
