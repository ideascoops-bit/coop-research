// The quick test for a building. Same sums as economics/tarboro.py, checked by tools/test_site.py.
function building({price, left, neighbors, soft, rate = 0.075, years = 25}) {
  const zero = price * soft, loan = Math.max(0, price * (1 - neighbors - soft)), r = rate / 12, n = years * 12;
  const monthly = r ? loan * r / (1 - Math.pow(1 + r, -n)) : loan / n;
  const debt = monthly * 12 + zero / years;
  return {debt, yearly: left - debt, own: price * neighbors, zero, loan};
}
if (typeof module !== "undefined") module.exports = {building};
