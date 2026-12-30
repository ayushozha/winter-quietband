import test from 'node:test'
import assert from 'node:assert/strict'
import * as model from './engine.mjs'
test('dominant frequency recovered',()=>{const a=model.spectrum(model.wave(10));assert.equal(a.indexOf(Math.max(...a)),9);assert.ok(model.share(a,8,12)>.8)})
test('zero signal',()=>assert.equal(model.share([0,0],1,2),0))
test('rejects short data',()=>assert.throws(()=>model.spectrum([])))
