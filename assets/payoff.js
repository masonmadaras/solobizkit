// Debt payoff simulation. Same rules as the Debt Payoff Planner spreadsheet:
// monthly interest = APR/12; extra payment + minimums of paid-off debts roll to the current target debt.
function simulatePayoff(debts, extra, strategy, maxMonths = 600) {
  const ds = debts.filter(d => d.balance > 0);
  const order = ds.map((d, i) => i).sort((a, b) =>
    strategy === "avalanche" ? (ds[b].apr - ds[a].apr) || a - b : (ds[a].balance - ds[b].balance) || a - b);
  const prio = {}; order.forEach((i, r) => (prio[i] = r));
  let bal = ds.map(d => d.balance), interest = 0, months = 0;
  const payoffMonth = ds.map(() => null), totals = [bal.reduce((a, b) => a + b, 0)];
  while (bal.some(b => b > 0.005) && months < maxMonths) {
    months++;
    const prev = bal.slice();
    const active = ds.map((_, i) => i).filter(i => prev[i] > 0.005);
    const tgt = Math.min(...active.map(i => prio[i]));
    const pool = extra + ds.reduce((a, d, i) => a + (prev[i] <= 0.005 ? d.min : 0), 0);
    for (let i = 0; i < ds.length; i++) {
      if (prev[i] <= 0.005) { bal[i] = 0; continue; }
      const it = prev[i] * ds[i].apr / 1200; interest += it;
      const pay = Math.min(prev[i] + it, ds[i].min + (prio[i] === tgt ? pool : 0));
      bal[i] = Math.max(0, prev[i] + it - pay);
      if (bal[i] <= 0.005 && payoffMonth[i] === null) payoffMonth[i] = months;
    }
    totals.push(bal.reduce((a, b) => a + b, 0));
  }
  const done = !bal.some(b => b > 0.005);
  return { months: done ? months : null, interest, payoffMonth, order, totals, debts: ds };
}
if (typeof module !== "undefined") module.exports = { simulatePayoff };
