import { test } from 'node:test';
import assert from 'node:assert/strict';
import { calculateTotal } from './pricing.mjs';
const fixed = process.env.EQ_LAB_FIXED === '1';
test('unit quantity multiplies price', () => assert.equal(calculateTotal(2,fixed),200));
test('unit empty cart totals zero', () => assert.equal(calculateTotal(0,fixed),0));
test('unit negative quantity rejected', () => assert.throws(()=>calculateTotal(-1,fixed),RangeError));
