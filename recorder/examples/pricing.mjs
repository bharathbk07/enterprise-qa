// The isolated lab's one pricing implementation, shared by unit and HTTP/UI tests.
export function validQuantity(quantity) {
  return Number.isInteger(quantity) && quantity >= 0 && quantity <= 20;
}
export function calculateTotal(quantity, fixed) {
  if (!validQuantity(quantity)) throw new RangeError('invalid quantity');
  return fixed ? 100 * quantity : (quantity ? 100 : 0);
}
