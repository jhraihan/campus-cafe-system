document.addEventListener('DOMContentLoaded', () => {
    const addButtons = document.querySelectorAll('.add-btn');
    let cart = [];

    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    function renderCartUI() {
        let cartUI = document.getElementById('floating-cart');
        
        if (cart.length === 0) {
            if (cartUI) cartUI.remove();
            return;
        }

        if (!cartUI) {
            cartUI = document.createElement('div');
            cartUI.id = 'floating-cart';
            cartUI.className = 'floating-cart middle-align';
            document.body.appendChild(cartUI);
            
            const timeLabel = document.createElement('label');
            timeLabel.innerText = "Pickup Time: ";
            
            const timeInput = document.createElement('input');
            timeInput.type = 'time';
            timeInput.id = 'pickup-time';
            timeInput.required = true;
            
            const checkoutBtn = document.createElement('button');
            checkoutBtn.id = 'checkout-btn';
            checkoutBtn.className = 'add-btn';
            checkoutBtn.addEventListener('click', processCheckout);
            
            cartUI.appendChild(timeLabel);
            cartUI.appendChild(timeInput);
            cartUI.appendChild(checkoutBtn);
        }
        
        const btn = document.getElementById('checkout-btn');
        btn.innerText = `Checkout (${cart.length} items)`;
    }

    addButtons.forEach(button => {
        button.addEventListener('click', function() {
            const itemId = this.getAttribute('data-id');
            const itemName = this.parentElement.querySelector('.food-name').innerText;
            
            cart.push({ id: itemId, name: itemName, quantity: 1 });
            
            this.innerText = 'Added!';
            
            setTimeout(() => {
                this.innerText = 'Add to Cart';
            }, 1000);

            renderCartUI();
        });
    });

    async function processCheckout() {
        const timeInput = document.getElementById('pickup-time').value;
        if (!timeInput) {
            alert("Please select a pickup time before checking out.");
            return;
        }

        const csrftoken = getCookie('csrftoken');
        const btn = document.getElementById('checkout-btn');
        btn.innerText = 'Processing...';

        try {
            const response = await fetch('/api/checkout/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': csrftoken
                },
                body: JSON.stringify({ 
                    cart: cart,
                    pickup_time: timeInput 
                })
            });

            const data = await response.json();

            // Handle the manual authentication check we added to the view
            if (response.status === 401) {
                alert("You need to login to place an order.");
                window.location.href = data.redirect;
                return;
            }

            if (response.ok && data.success) {
                alert('Order placed successfully!');
                cart = []; 
                window.location.href = '/my-orders/';
            } else {
                alert('Error: ' + (data.error || 'Something went wrong.'));
                btn.innerText = `Checkout (${cart.length} items)`;
            }
        } catch (error) {
            console.error('Error:', error);
            alert('A network error occurred.');
            btn.innerText = `Checkout (${cart.length} items)`;
        }
    }
});