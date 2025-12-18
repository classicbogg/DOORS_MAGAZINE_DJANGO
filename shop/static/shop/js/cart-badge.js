function getCart() {
  return JSON.parse(localStorage.getItem('cart') || '[]');
}

function updateCartBadge() {
  var cart = getCart();
  var totalQty = cart.reduce(function(sum, item){
    return sum + item.qty;
  }, 0);

  var badge = document.getElementById('cartCount');
  if (badge) badge.textContent = totalQty;
}

document.addEventListener('DOMContentLoaded', updateCartBadge);
