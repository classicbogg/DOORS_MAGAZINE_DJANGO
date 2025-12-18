function updateCartBadge() {
  var cart = getCart();
  var totalQty = cart.reduce(function(sum, item){ return sum + item.qty; }, 0);
  var badge = document.getElementById('cartCount');
  if (badge) badge.textContent = totalQty;
}
// storage
function getCart() {
  return JSON.parse(localStorage.getItem('cart') || '[]');
}

function setCart(cart) {
  localStorage.setItem('cart', JSON.stringify(cart));
}


function formatRub(n) {
  return n.toLocaleString('ru-RU') + ' ₽';
}

// render 
function renderCart() {
  var cartList = document.getElementById('cartList');
  var itemsTotalEl = document.getElementById('itemsTotal');
  var grandTotalEl = document.getElementById('grandTotal');

  var cart = getCart();

  if (cart.length === 0) {
    cartList.innerHTML =
      '<div class="card" style="padding:18px ">Корзина пуста. Перейдите в <a href="catalog.html">каталог</a>.</div>';
    itemsTotalEl.textContent = formatRub(0);
    grandTotalEl.textContent = formatRub(0);
    return;
  }

  cartList.innerHTML = cart.map(function(item) {
    var sum = item.price * item.qty;

    return `
      <div class="cart-card" data-id="${item.id}">
        <img src="${item.image}" alt="${item.title}">
        <div>
          <p class="cart-title">${item.title}</p>
          <p class="cart-meta">Цена: ${formatRub(item.price)}</p>

          <div class="qty" style="margin-top:12px">
            <button type="button" class="qty-minus">-</button>
            <strong class="qty-value">${item.qty}</strong>
            <button type="button" class="qty-plus">+</button>
          </div>
        </div>

        <div style="text-align:right">
          <p class="cart-title">${formatRub(sum)}</p>
          <button type="button" class="btn btn-ghost cart-remove" style="margin-top:10px">Удалить</button>
        </div>
      </div>
    `;
  }).join('');

  var itemsTotal = cart.reduce(function(sum, x) {
    return sum + x.price * x.qty;
  }, 0);

  itemsTotalEl.textContent = formatRub(itemsTotal);
  grandTotalEl.textContent = formatRub(itemsTotal);
}

//  events 
document.addEventListener('click', function(e) {
  var card = e.target.closest('.cart-card');
  if (!card) return;

  var id = card.getAttribute('data-id');
  var cart = getCart();
  var item = cart.find(function(x){ return x.id === id; });
  if (!item) return;

  if (e.target.classList.contains('qty-plus')) {
    item.qty += 1;
    setCart(cart);
    renderCart();
      updateCartBadge();
  }

  if (e.target.classList.contains('qty-minus')) {
    item.qty -= 1;
    if (item.qty <= 0) {
      cart = cart.filter(function(x){ return x.id !== id; });
    }
    setCart(cart);
    renderCart();
      updateCartBadge();
  }

  if (e.target.classList.contains('cart-remove')) {
    cart = cart.filter(function(x){ return x.id !== id; });
    setCart(cart);
    renderCart();
      updateCartBadge();
  }
});


renderCart();
  updateCartBadge();
