// Shared config. When the store is live, set PRODUCT_URL to the real checkout link and every page updates.
window.SITE = {
  name: "SoloBizKit",
  PRODUCT_URL: "https://masonmadaras.gumroad.com/l/freelancer-tracker", // placeholder until store is live
  PRODUCTS: { // data-product="kit" etc.; empty value = PRODUCT_URL
    kit: "https://masonmadaras.gumroad.com/l/client-kit",
    debt: "https://masonmadaras.gumroad.com/l/debt-planner",
  },
};
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-product]").forEach(a => (a.href = window.SITE.PRODUCTS[a.dataset.product] || window.SITE.PRODUCT_URL));
  const y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();
});
function money(n, cur = "$") {
  if (!isFinite(n)) n = 0;
  return cur + n.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
