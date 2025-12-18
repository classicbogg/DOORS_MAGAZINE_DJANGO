
    function switchImage(event) {
      var newSrc = event.target.getAttribute('data-src');
      var newAlt = event.target.getAttribute('data-alt');
      var current = document.getElementById('currentImage');
      if (current && newSrc) {
        current.setAttribute('src', newSrc);
         if (newAlt) current.setAttribute('alt', newAlt);
      }
      var thumbs = document.querySelectorAll('.gallery-thumbs .thumb');
      thumbs.forEach(function(t) {
        t.classList.remove('active');
      });
      event.target.classList.add('active');
    }

    function getCart() {
  return JSON.parse(localStorage.getItem('cart') || '[]');
}

function setCart(cart) {
  localStorage.setItem('cart', JSON.stringify(cart));
}

function updateCartBadge() {
  var cart = getCart();
  var total = cart.reduce(function(sum, item){ return sum + item.qty; }, 0);
  var badge = document.getElementById('cartCount');
  if (badge) badge.textContent = total;
}

var btn = document.getElementById('addToCartBtn');
if (btn) {
  btn.addEventListener('click', function(){
    var item = {
      id: btn.dataset.id,
      title: btn.dataset.title,
      price: Number(btn.dataset.price),
      image: btn.dataset.image,
      qty: 1
    };

    var cart = getCart();
    var found = cart.find(function(x){ return x.id === item.id; });

    if (found) {
      found.qty += 1;
    } else {
      cart.push(item);
    }

    setCart(cart);
    updateCartBadge();
  });
}

updateCartBadge();

