/* ==========================================================================
   Cafe Inferno by Rudra - Interactive Application Logic & Python API Connectors
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    // --- 25 Menu Items Database (Pricing ranging from 200 to 750 INR) ---
    const menuData = [
        // COFFEES (Spotlight)
        {
            id: 'c1',
            title: 'Inferno Flambé Cappuccino',
            category: 'coffee',
            price: 280,
            desc: 'Double espresso pull with steamed milk, topped with a caramelized brown sugar crust ignited table-side.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1541167760496-1628856ab772?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'c2',
            title: 'Spiced Amber Latte',
            category: 'coffee',
            price: 260,
            desc: 'Rich espresso blended with velvety textured milk, infused with cinnamon, green cardamom, and organic maple syrup.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'c3',
            title: 'Hazelnut Charcoal Brew',
            category: 'coffee',
            price: 290,
            desc: 'Slow-dripped cold brew coffee blended with activated coconut charcoal and sweet roasted hazelnut syrup.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1517701550927-30cf4ba1dba5?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'c4',
            title: 'Classic Irish Roast',
            category: 'coffee',
            price: 320,
            desc: 'Dark roast espresso, non-alcoholic Irish cream infusion, topped with a thick layer of cold-whipped heavy cream.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'c5',
            title: 'Cocoa Smoked Mocha',
            category: 'coffee',
            price: 300,
            desc: 'Espresso infused with dark cocoa powder smoked over oak chips, steamed milk, and dark chocolate curls.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1578314675249-a6910f80cc4e?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'c6',
            title: 'Rosemary Espresso Tonic',
            category: 'coffee',
            price: 270,
            desc: 'A refreshing iced blend of single-origin espresso, premium tonic water, and a charred sprig of fresh rosemary.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1553909489-cd47e0907980?q=80&w=600&auto=format&fit=crop'
        },

        // MATCHAS (Spotlight)
        {
            id: 'm1',
            title: 'Ceremonial Uji Matcha Latte',
            category: 'matcha',
            price: 350,
            desc: 'Stone-ground premium Uji matcha whisked to perfect frothiness, served with sweet steamed milk.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1536256263959-770b48d82b0a?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'm2',
            title: 'Lavender Sweet Honey Matcha',
            category: 'matcha',
            price: 380,
            desc: 'Vibrant green matcha whisked with lavender-infused honey and almond milk over ice.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1515694590185-73647ba02c10?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'm3',
            title: 'Iced Coconut Matcha Sparkler',
            category: 'matcha',
            price: 390,
            desc: 'A layering of coconut water, cold whisked matcha, and sparkling club soda with lime.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'm4',
            title: 'Charcoal Swirl Matcha',
            category: 'matcha',
            price: 420,
            desc: 'Beautiful swirling layers of activated charcoal espresso syrup, traditional matcha, and oat milk.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1576092768241-dec231879fc3?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'm5',
            title: 'Matcha Affogato Float',
            category: 'matcha',
            price: 450,
            desc: 'A thick scoop of madagascar vanilla ice cream drowned in a hot double-whisk of ceremonial matcha.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1563805042-7684c019e1cb?q=80&w=600&auto=format&fit=crop'
        },

        // PIZZAS (Spotlight)
        {
            id: 'p1',
            title: 'Diablo Inferno Pizza',
            category: 'pizza',
            price: 590,
            desc: 'Spicy house marinara, melted mozzarella, peri-peri chunks, jalapenos, and a finishing drizzle of hot honey.',
            veg: true,
            spicy: true,
            image: 'https://images.unsplash.com/photo-1513104890138-7c749659a591?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'p2',
            title: 'Rustic Truffle Mushroom Pizza',
            category: 'pizza',
            price: 650,
            desc: 'Creamy garlic sauce base, forest shiitake, button mushrooms, fresh mozzarella, finished with white truffle oil.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1604068549290-dea0e4a305ca?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'p3',
            title: 'Margherita Supreme',
            category: 'pizza',
            price: 480,
            desc: 'Classic slow-cooked heirloom tomato pomodoro, fresh buffalo mozzarella, hand-torn basil leaves, extra virgin olive oil.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'p4',
            title: 'Garden Pesto Feta Pizza',
            category: 'pizza',
            price: 520,
            desc: 'Herby basil pesto, flame-roasted bell peppers, red onions, kalamata olives, topped with crumbled high-grade feta.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1593560708920-61dd98c46a4e?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'p5',
            title: 'Smoky Tandoori Paneer Pizza',
            category: 'pizza',
            price: 560,
            desc: 'Tandoori marinated paneer cubes, smoky molasses barbecue sauce, red onions, bell peppers, mozzarella cheese.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'p6',
            title: 'Four-Cheese Campfire Pizza',
            category: 'pizza',
            price: 620,
            desc: 'Stone-baked crust loaded with a decadent blend of mozzarella, sharp cheddar, creamy gorgonzola, and aged parmesan.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1573821663912-569905455b1c?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'p7',
            title: 'Spicy Peri-Peri Volcano Pizza',
            category: 'pizza',
            price: 680,
            desc: 'A fiery combination of red hot ghost pepper sauce, spiked bell peppers, red jalapenos, onion rings, and peri-peri drizzle.',
            veg: true,
            spicy: true,
            image: 'https://images.unsplash.com/photo-1628840042765-356cda07504e?q=80&w=600&auto=format&fit=crop'
        },

        // BURGERS
        {
            id: 'b1',
            title: 'Inferno Smoked Cheese Burger',
            category: 'burger',
            price: 380,
            desc: 'Handmade spiced vegetable patty, smoked cheddar, house burger sauce, inside a charcoal toasted brioche bun.',
            veg: true,
            spicy: true,
            image: 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'b2',
            title: 'Crispy Portobello Melt Burger',
            category: 'burger',
            price: 420,
            desc: 'Panko-crusted whole portobello mushroom stuffed with swiss cheese, garlic aioli, lettuce, and sliced tomato.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1550547660-d9450f859349?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'b3',
            title: 'Avocado Crunch Brioche Burger',
            category: 'burger',
            price: 460,
            desc: 'Crispy mixed bean patty, chunky fresh avocado mash, spicy chipotle spread, and crunchy pickled cucumber pickles.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1586190848861-99aa4a171e90?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'b4',
            title: 'Spicy Sriracha Paneer Burger',
            category: 'burger',
            price: 390,
            desc: 'Crispy fried cottage cheese slab tossed in zesty sriracha sauce, sesame coleslaw, and fresh green lettuce.',
            veg: true,
            spicy: true,
            image: 'https://images.unsplash.com/photo-1521305916504-4a1121188589?q=80&w=600&auto=format&fit=crop'
        },

        // DESSERTS & SIDES
        {
            id: 'd1',
            title: 'Sizzling Skillet Brownie',
            category: 'sides',
            price: 390,
            desc: 'Rich walnut chocolate brownie served on a hot iron skillet with bubbling chocolate fudge sauce and vanilla gelato.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1606313564200-e75d5e30476c?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'd2',
            title: 'Lotus Biscoff Tiramisu',
            category: 'sides',
            price: 420,
            desc: 'A cozy twist on tiramisu using Biscoff cookie butter, espresso-soaked ladyfingers, and mascarpone cream.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'd3',
            title: 'Wood-Fired Garlic Dough Knots',
            category: 'sides',
            price: 250,
            desc: 'Twisted pizza dough knots baked in the fire brick oven, brushed with herb garlic butter, served with hot marinara.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1608897013039-887f21d8c804?q=80&w=600&auto=format&fit=crop'
        },
        {
            id: 'd4',
            title: 'Smoked Paprika Cheese Fries',
            category: 'sides',
            price: 290,
            desc: 'Crispy golden potato fries seasoned with smoked paprika and smothered in our hot-melt cheddar cheese sauce.',
            veg: true,
            spicy: false,
            image: 'https://images.unsplash.com/photo-1573080496219-bb080dd4f877?q=80&w=600&auto=format&fit=crop'
        }
    ];

    // --- DOM Elements ---
    const menuGrid = document.getElementById('menu-grid');
    const spotlightGrid = document.getElementById('spotlight-grid');
    const filterButtons = document.querySelectorAll('.filter-btn');
    const header = document.querySelector('.header');
    const cartToggleBtn = document.getElementById('cart-toggle-btn');
    const closeDrawerBtn = document.getElementById('close-drawer-btn');
    const orderDrawer = document.getElementById('order-drawer');
    const cartItemsContainer = document.getElementById('cart-items');
    const cartCountBadge = document.querySelector('.cart-count');
    const cartSubtotal = document.getElementById('cart-subtotal');
    const cartTax = document.getElementById('cart-tax');
    const cartTotal = document.getElementById('cart-total');
    const checkoutBtn = document.getElementById('checkout-btn');
    const toastContainer = document.getElementById('toast-container');
    const soundscapeToggle = document.getElementById('soundscape-toggle');
    const rainSlider = document.getElementById('rain-volume');
    const fireSlider = document.getElementById('fire-volume');
    const addReviewForm = document.getElementById('add-review-form');
    const reviewsFeed = document.getElementById('reviews-feed');
    const cafeInquiryForm = document.getElementById('cafe-inquiry-form');
    
    // Booking Form & Checkouts
    const tableBookingForm = document.getElementById('table-booking-form');
    const deliveryModeSelect = document.getElementById('delivery-mode');
    const dineInDetails = document.getElementById('dine-in-details');
    const deliveryDetails = document.getElementById('delivery-details');
    const paymentModeSelect = document.getElementById('payment-mode');
    const cartSuggestionsBox = document.getElementById('cart-suggestions');

    // Customization Modal Elements
    const customizationModal = document.getElementById('customization-modal');
    const closeModalBtn = document.getElementById('close-modal-btn');
    const customizationForm = document.getElementById('customization-form');
    const modalItemTitle = document.getElementById('modal-item-title');
    const modalItemDesc = document.getElementById('modal-item-desc');
    const modalItemId = document.getElementById('modal-item-id');
    const milkOptionsGroup = document.getElementById('milk-options-group');
    const pizzaOptionsGroup = document.getElementById('pizza-options-group');
    const customNotesInput = document.getElementById('item-custom-notes');

    // --- Initialize Cart State ---
    let cart = JSON.parse(localStorage.getItem('cafe_cart')) || [];

    // --- Render Menu Items ---
    function renderMenu(items) {
        menuGrid.innerHTML = '';
        items.forEach(item => {
            const card = document.createElement('article');
            card.className = `menu-item-card reveal`;
            card.setAttribute('data-category', item.category);

            // Badges
            let badgeHTML = item.veg 
                ? `<span class="badge-tag veg"><i class="fa-solid fa-circle"></i> Veg</span>` 
                : `<span class="badge-tag non-veg"><i class="fa-solid fa-circle"></i> Non-Veg</span>`;
            if (item.spicy) {
                badgeHTML += `<span class="badge-tag spicy"><i class="fa-solid fa-fire"></i> Spicy</span>`;
            }

            // Coffee floating steam
            const steamEffect = item.category === 'coffee' || item.category === 'matcha'
                ? `<div class="steam-container">
                    <div class="steam-line"></div>
                    <div class="steam-line"></div>
                    <div class="steam-line"></div>
                   </div>`
                : '';

            card.innerHTML = `
                ${steamEffect}
                <div class="menu-item-img-wrap">
                    <img src="${item.image}" alt="${item.title}" class="menu-item-img">
                </div>
                <div class="item-badges">
                    ${badgeHTML}
                </div>
                <div class="item-info">
                    <h3 class="item-title">${item.title}</h3>
                    <p class="item-desc">${item.desc}</p>
                </div>
                <div class="item-footer">
                    <span class="item-price">₹${item.price}</span>
                    <button class="add-order-btn" data-id="${item.id}" aria-label="Customize ${item.title}">
                        <i class="fa-solid fa-plus"></i>
                    </button>
                </div>
            `;
            menuGrid.appendChild(card);
        });

        observeScrollReveals();
    }

    // --- Render Spotlight Items ---
    function renderSpotlight() {
        if (!spotlightGrid) return;
        const spotlightIds = ['c1', 'm1', 'p1', 'b1', 'd1'];
        const spotlightItems = menuData.filter(item => spotlightIds.includes(item.id));
        
        spotlightGrid.innerHTML = '';
        spotlightItems.forEach(item => {
            const card = document.createElement('article');
            card.className = `menu-item-card spotlight-menu-item-card reveal`;
            card.setAttribute('data-category', item.category);
            
            let badgeHTML = `<span class="badge-tag" style="background-color: #F6EDE4; color: #8C3B1A; border: 1px solid rgba(140, 59, 26, 0.2);"><i class="fa-solid fa-star"></i> Spotlight</span>`;
            badgeHTML += item.veg 
                ? ` <span class="badge-tag veg"><i class="fa-solid fa-circle"></i> Veg</span>` 
                : ` <span class="badge-tag non-veg"><i class="fa-solid fa-circle"></i> Non-Veg</span>`;
            if (item.spicy) {
                badgeHTML += ` <span class="badge-tag spicy"><i class="fa-solid fa-fire"></i> Spicy</span>`;
            }

            const steamEffect = item.category === 'coffee' || item.category === 'matcha'
                ? `<div class="steam-container">
                    <div class="steam-line"></div>
                    <div class="steam-line"></div>
                    <div class="steam-line"></div>
                   </div>`
                : '';

            card.innerHTML = `
                ${steamEffect}
                <div class="menu-item-img-wrap">
                    <img src="${item.image}" alt="${item.title}" class="menu-item-img">
                </div>
                <div class="item-badges">
                    ${badgeHTML}
                </div>
                <div class="item-info">
                    <h3 class="item-title">${item.title}</h3>
                    <p class="item-desc">${item.desc}</p>
                </div>
                <div class="item-footer">
                    <span class="item-price">₹${item.price}</span>
                    <button class="add-order-btn" data-id="${item.id}" aria-label="Customize ${item.title}">
                        <i class="fa-solid fa-plus"></i>
                    </button>
                </div>
            `;
            spotlightGrid.appendChild(card);
        });
    }

    // --- Filter Menu Logic ---
    function filterMenu(category) {
        filterButtons.forEach(btn => {
            if (btn.getAttribute('data-category') === category) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });

        const cards = document.querySelectorAll('.menu-item-card');
        cards.forEach(card => {
            const itemCat = card.getAttribute('data-category');
            if (category === 'all' || itemCat === category) {
                card.style.display = 'flex';
                setTimeout(() => {
                    card.style.opacity = '1';
                    card.style.transform = 'translateY(0)';
                }, 50);
            } else {
                card.style.display = 'none';
            }
        });
    }

    // Filter Buttons Listeners
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const cat = btn.getAttribute('data-category');
            filterMenu(cat);
        });
    });

    // --- Header Scrolled Effect ---
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });

    // --- Customization Modal Controls ---
    menuGrid.addEventListener('click', (e) => {
        const btn = e.target.closest('.add-order-btn');
        if (!btn) return;

        const id = btn.getAttribute('data-id');
        const item = menuData.find(m => m.id === id);
        if (item) {
            openCustomizationModal(item);
        }
    });

    if (spotlightGrid) {
        spotlightGrid.addEventListener('click', (e) => {
            const btn = e.target.closest('.add-order-btn');
            if (!btn) return;

            const id = btn.getAttribute('data-id');
            const item = menuData.find(m => m.id === id);
            if (item) {
                openCustomizationModal(item);
            }
        });
    }

    function openCustomizationModal(item) {
        modalItemId.value = item.id;
        modalItemTitle.textContent = `Customize: ${item.title}`;
        modalItemDesc.textContent = item.desc;
        customNotesInput.value = '';

        // Reset selections
        document.getElementById('size-regular').checked = true;
        document.getElementById('milk-whole').checked = true;
        document.getElementById('top-cheese').checked = false;
        document.getElementById('top-jalapenos').checked = false;
        document.getElementById('top-olives').checked = false;

        // Show group based on category
        if (item.category === 'coffee' || item.category === 'matcha') {
            milkOptionsGroup.style.display = 'block';
            pizzaOptionsGroup.style.display = 'none';
        } else if (item.category === 'pizza') {
            milkOptionsGroup.style.display = 'none';
            pizzaOptionsGroup.style.display = 'block';
        } else {
            milkOptionsGroup.style.display = 'none';
            pizzaOptionsGroup.style.display = 'none';
        }

        customizationModal.style.display = 'flex';
    }

    closeModalBtn.addEventListener('click', () => customizationModal.style.display = 'none');
    window.addEventListener('click', (e) => {
        if (e.target === customizationModal) {
            customizationModal.style.display = 'none';
        }
    });

    // Customization submit
    customizationForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const id = modalItemId.value;
        const item = menuData.find(m => m.id === id);
        if (!item) return;

        const size = document.querySelector('input[name="item-size"]:checked').value;
        let milk = null;
        let toppings = [];

        let finalPrice = item.price;

        if (size === 'Large') {
            finalPrice += 50;
        }

        if (item.category === 'coffee' || item.category === 'matcha') {
            milk = document.querySelector('input[name="item-milk"]:checked').value;
            if (milk === 'Almond Milk') finalPrice += 40;
            if (milk === 'Oat Milk') finalPrice += 50;
        } else if (item.category === 'pizza') {
            if (document.getElementById('top-cheese').checked) { toppings.push('Extra Cheese'); finalPrice += 60; }
            if (document.getElementById('top-jalapenos').checked) { toppings.push('Jalapenos'); finalPrice += 30; }
            if (document.getElementById('top-olives').checked) { toppings.push('Olives'); finalPrice += 30; }
        }

        const notes = customNotesInput.value.strip ? customNotesInput.value.strip() : customNotesInput.value.trim();

        // Create unique ID based on selections to differentiate same base item with different mods
        const instanceId = `${item.id}_${size}_${milk || ''}_${toppings.join('_')}_${notes.substring(0, 10)}`;

        const cartItem = {
            instanceId: instanceId,
            id: item.id,
            title: item.title,
            basePrice: item.price,
            price: finalPrice,
            category: item.category,
            size: size,
            milk: milk,
            toppings: toppings,
            notes: notes,
            quantity: 1
        };

        const existing = cart.find(i => i.instanceId === cartItem.instanceId);
        if (existing) {
            existing.quantity += 1;
        } else {
            cart.push(cartItem);
        }

        updateCart();
        customizationModal.style.display = 'none';
        showToast(`<i class="fa-solid fa-check"></i> Added ${item.title} (Customized) to cart!`, 'cart-add');
    });

    // --- Cart Drawer Controls ---
    cartToggleBtn.addEventListener('click', () => orderDrawer.classList.add('open'));
    closeDrawerBtn.addEventListener('click', () => orderDrawer.classList.remove('open'));

    // Toggle address / table fields based on delivery mode
    deliveryModeSelect.addEventListener('change', () => {
        const val = deliveryModeSelect.value;
        if (val === 'dine-in') {
            dineInDetails.style.display = 'block';
            deliveryDetails.style.display = 'none';
        } else if (val === 'delivery') {
            dineInDetails.style.display = 'none';
            deliveryDetails.style.display = 'block';
        } else {
            dineInDetails.style.display = 'none';
            deliveryDetails.style.display = 'none';
        }
    });

    // Update Cart UI
    function updateCart() {
        localStorage.setItem('cafe_cart', JSON.stringify(cart));
        const count = cart.reduce((sum, item) => sum + item.quantity, 0);
        cartCountBadge.textContent = count;

        if (cart.length === 0) {
            cartItemsContainer.innerHTML = `<p class="empty-cart-message">Your order stack is empty. Add items from the menu to ignite the fire!</p>`;
            cartSubtotal.textContent = '₹0.00';
            cartTax.textContent = '₹0.00';
            cartTotal.textContent = '₹0.00';
            cartSuggestionsBox.style.display = 'none';
            return;
        }

        cartItemsContainer.innerHTML = '';
        let sub = 0;

        cart.forEach(item => {
            sub += item.price * item.quantity;
            const itemEl = document.createElement('div');
            itemEl.className = 'cart-item';
            
            // Format customizations summary text
            let modsList = [];
            modsList.push(`Size: ${item.size}`);
            if (item.milk) modsList.push(`Milk: ${item.milk}`);
            if (item.toppings && item.toppings.length > 0) modsList.push(`Toppings: ${item.toppings.join(', ')}`);
            
            const modsHTML = modsList.length > 0 
                ? `<div class="cart-item-customizations">${modsList.join(' | ')}</div>` 
                : '';
            const notesHTML = item.notes 
                ? `<div class="cart-item-notes"><i class="fa-solid fa-message"></i> Request: "${item.notes}"</div>` 
                : '';

            itemEl.innerHTML = `
                <div class="cart-item-info">
                    <div class="cart-item-title">${item.title}</div>
                    ${modsHTML}
                    ${notesHTML}
                    <div class="cart-item-price">₹${item.price} each</div>
                </div>
                <div class="cart-item-qty">
                    <button class="qty-btn dec-qty" data-instance="${item.instanceId}"><i class="fa-solid fa-minus"></i></button>
                    <span class="qty-val">${item.quantity}</span>
                    <button class="qty-btn inc-qty" data-instance="${item.instanceId}"><i class="fa-solid fa-plus"></i></button>
                </div>
                <button class="remove-cart-item" data-instance="${item.instanceId}" aria-label="Remove item"><i class="fa-solid fa-trash-can"></i></button>
            `;
            cartItemsContainer.appendChild(itemEl);
        });

        const taxVal = Math.round(sub * 0.18);
        const totalVal = sub + taxVal;

        cartSubtotal.textContent = `₹${sub.toLocaleString('en-IN')}`;
        cartTax.textContent = `₹${taxVal.toLocaleString('en-IN')}`;
        cartTotal.textContent = `₹${totalVal.toLocaleString('en-IN')}`;

        // Render Up-selling Suggestions
        renderSuggestions();
    }

    // Suggestions Logic
    function renderSuggestions() {
        const hasPizza = cart.some(i => i.category === 'pizza');
        const hasCoffee = cart.some(i => i.category === 'coffee' || i.category === 'matcha');
        const hasDessert = cart.some(i => i.category === 'sides');

        cartSuggestionsBox.innerHTML = '';
        
        if (hasPizza && !hasCoffee) {
            cartSuggestionsBox.style.display = 'block';
            cartSuggestionsBox.innerHTML = `
                <div>🍕 Pair your pizza with a refreshing drink!</div>
                <div class="cart-suggest-card">
                    <span class="cart-suggest-title">Ceremonial Uji Matcha Latte</span>
                    <button class="cart-suggest-btn" data-suggest="m1">Add (₹350)</button>
                </div>
            `;
        } else if (hasCoffee && !hasDessert) {
            cartSuggestionsBox.style.display = 'block';
            cartSuggestionsBox.innerHTML = `
                <div>☕ Sweeten your stack! Pair coffee with dessert.</div>
                <div class="cart-suggest-card">
                    <span class="cart-suggest-title">Sizzling Skillet Brownie</span>
                    <button class="cart-suggest-btn" data-suggest="d1">Add (₹390)</button>
                </div>
            `;
        } else {
            cartSuggestionsBox.style.display = 'none';
        }
    }

    // Listen to suggest buttons
    cartSuggestionsBox.addEventListener('click', (e) => {
        const btn = e.target.closest('.cart-suggest-btn');
        if (!btn) return;
        const suggestId = btn.getAttribute('data-suggest');
        const item = menuData.find(m => m.id === suggestId);
        if (item) {
            openCustomizationModal(item);
        }
    });

    // Cart modification actions
    cartItemsContainer.addEventListener('click', (e) => {
        const btn = e.target.closest('.qty-btn');
        const removeBtn = e.target.closest('.remove-cart-item');

        if (btn) {
            const instanceId = btn.getAttribute('data-instance');
            const cartItem = cart.find(i => i.instanceId === instanceId);
            if (!cartItem) return;

            if (btn.classList.contains('inc-qty')) {
                cartItem.quantity += 1;
            } else if (btn.classList.contains('dec-qty')) {
                cartItem.quantity -= 1;
                if (cartItem.quantity <= 0) {
                    cart = cart.filter(i => i.instanceId !== instanceId);
                }
            }
            updateCart();
        }

        if (removeBtn) {
            const instanceId = removeBtn.getAttribute('data-instance');
            const cartItem = cart.find(i => i.instanceId === instanceId);
            cart = cart.filter(i => i.instanceId !== instanceId);
            updateCart();
            if (cartItem) {
                showToast(`<i class="fa-solid fa-trash-can"></i> Removed ${cartItem.title}`, 'checkout');
            }
        }
    });

    // --- Checkout Posting to Backend ---
    checkoutBtn.addEventListener('click', () => {
        if (cart.length === 0) return;

        const mode = deliveryModeSelect.value;
        const payOption = paymentModeSelect.value;
        
        let extraMsg = `Delivery Mode: ${mode.toUpperCase()}. Payment Option: ${payOption.toUpperCase()}. `;
        if (mode === 'dine-in') {
            const tNum = document.getElementById('checkout-table-num').value;
            if (!tNum) {
                stToast("Please enter your Table Number.", "error");
                return;
            }
            extraMsg += `Table: ${tNum}.`;
        } else if (mode === 'delivery') {
            const addr = document.getElementById('checkout-address').value;
            if (!addr.trim()) {
                stToast("Please enter your delivery address.", "error");
                return;
            }
            extraMsg += `Address: ${addr}.`;
        }

        // Format cart items summary for the backend inquiry message box
        let cartSummary = [];
        cart.forEach(i => {
            let mods = `Size: ${i.size}`;
            if (i.milk) mods += `, Milk: ${i.milk}`;
            if (i.toppings && i.toppings.length > 0) mods += `, Toppings: ${i.toppings.join('/')}`;
            cartSummary.push(`${i.quantity}x ${i.title} (${mods}) [Note: ${i.notes || 'None'}]`);
        });

        const queryPayload = {
            name: "Cart Customer",
            email: "checkout@cafeinferno.com",
            subject: `Checkout Order - ${mode.toUpperCase()}`,
            message: `Checkout details: ${extraMsg}. Item stack: \n- ${cartSummary.join('\n- ')}`,
            custom_items: cartSummary,
            delivery_mode: mode,
            total_paid: cartTotal.textContent,
            payment_method: payOption
        };

        // Post order request to Python backend
        fetch('/api/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(queryPayload)
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                showToast(`<i class="fa-solid fa-fire-burner"></i> Order Placed Successfully! Fire stoking in progress...`, 'success');
                // Clear cart
                cart = [];
                updateCart();
                setTimeout(() => orderDrawer.classList.remove('open'), 2000);
            } else {
                showToast("Checkout API error. Please try again.", "error");
            }
        })
        .catch(err => {
            console.error("Checkout post failed, running fallback simulated checkout.", err);
            // Fallback simulated checkout
            showToast(`<i class="fa-solid fa-fire-burner"></i> Order Received! Fire stoking in progress...`, 'success');
            cart = [];
            updateCart();
            setTimeout(() => orderDrawer.classList.remove('open'), 1500);
        });
    });

    // --- Table Booking Posting ---
    tableBookingForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const payload = {
            name: document.getElementById('book-name').value,
            email: document.getElementById('book-email').value,
            phone: document.getElementById('book-phone').value,
            guests: document.getElementById('book-guests').value,
            date: document.getElementById('book-date').value,
            time: document.getElementById('book-time').value,
            area: document.getElementById('book-area').value,
            notes: document.getElementById('book-notes').value
        };

        fetch('/api/book', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                showToast(`<i class="fa-solid fa-calendar-check"></i> Reservation confirmed! ID: ${data.booking_id}`, 'success');
                tableBookingForm.reset();
            } else {
                showToast("Booking failed. Ensure all details are entered correctly.", "error");
            }
        })
        .catch(err => {
            console.error("Booking post failed, running fallback mock confirmation.", err);
            showToast(`<i class="fa-solid fa-calendar-check"></i> Table booked locally! Thank you.`, 'success');
            tableBookingForm.reset();
        });
    });

    // --- Toast Notifications ---
    function showToast(message, type = '') {
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = message;
        toastContainer.appendChild(toast);

        setTimeout(() => {
            toast.style.opacity = '0';
            toast.style.transform = 'translateX(-30px)';
            setTimeout(() => toast.remove(), 400);
        }, 3000);
    }

    // --- Procedural Cozy Soundscape Engine ---
    let audioCtx = null;
    let rainNode = null;
    let fireNode = null;
    let soundRunning = false;

    function createNoiseBuffer(seconds = 2) {
        if (!audioCtx) return null;
        const bufferSize = audioCtx.sampleRate * seconds;
        const buffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
            data[i] = Math.random() * 2 - 1;
        }
        return buffer;
    }

    function initSoundscape() {
        const AudioContext = window.AudioContext || window.webkitAudioContext;
        audioCtx = new AudioContext();

        // Rain
        const rainBuffer = createNoiseBuffer();
        const rainSource = audioCtx.createBufferSource();
        rainSource.buffer = rainBuffer;
        rainSource.loop = true;

        const rainFilter = audioCtx.createBiquadFilter();
        rainFilter.type = 'lowpass';
        rainFilter.frequency.setValueAtTime(450, audioCtx.currentTime);

        rainNode = audioCtx.createGain();
        rainNode.gain.setValueAtTime(rainSlider.value / 250, audioCtx.currentTime);

        rainSource.connect(rainFilter);
        rainFilter.connect(rainNode);
        rainNode.connect(audioCtx.destination);
        rainSource.start();

        // Fire
        const fireBuffer = createNoiseBuffer(3);
        const fireSource = audioCtx.createBufferSource();
        fireSource.buffer = fireBuffer;
        fireSource.loop = true;

        const fireFilter = audioCtx.createBiquadFilter();
        fireFilter.type = 'bandpass';
        fireFilter.frequency.setValueAtTime(150, audioCtx.currentTime);
        fireFilter.Q.setValueAtTime(1.0, audioCtx.currentTime);

        fireNode = audioCtx.createGain();
        fireNode.gain.setValueAtTime(fireSlider.value / 200, audioCtx.currentTime);

        fireSource.connect(fireFilter);
        fireFilter.connect(fireNode);
        fireNode.connect(audioCtx.destination);
        fireSource.start();

        // Fire Crackle
        setInterval(() => {
            if (!soundRunning || audioCtx.state === 'suspended') return;
            if (Math.random() < 0.3) {
                triggerFireCrackle();
            }
        }, 150);
    }

    function triggerFireCrackle() {
        if (!audioCtx) return;
        const crackleBuffer = audioCtx.createBuffer(1, audioCtx.sampleRate * 0.03, audioCtx.sampleRate);
        const data = crackleBuffer.getChannelData(0);
        for (let i = 0; i < data.length; i++) {
            data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (audioCtx.sampleRate * 0.005));
        }

        const source = audioCtx.createBufferSource();
        source.buffer = crackleBuffer;

        const filter = audioCtx.createBiquadFilter();
        filter.type = 'highpass';
        filter.frequency.setValueAtTime(3000 + Math.random() * 2000, audioCtx.currentTime);

        const gain = audioCtx.createGain();
        const randVol = (Math.random() * 0.15 + 0.05) * (fireSlider.value / 100);
        gain.gain.setValueAtTime(randVol, audioCtx.currentTime);

        source.connect(filter);
        filter.connect(gain);
        gain.connect(audioCtx.destination);
        source.start();
    }

    soundscapeToggle.addEventListener('click', async () => {
        if (!audioCtx) initSoundscape();
        if (audioCtx.state === 'suspended') await audioCtx.resume();

        if (!soundRunning) {
            rainNode.gain.setValueAtTime(rainSlider.value / 250, audioCtx.currentTime);
            fireNode.gain.setValueAtTime(fireSlider.value / 200, audioCtx.currentTime);
            soundscapeToggle.classList.add('playing');
            soundscapeToggle.querySelector('i').className = 'fa-solid fa-volume-high';
            soundRunning = true;
            showToast(`<i class="fa-solid fa-cloud-rain"></i> Ambient soundscape ignited!`, 'success');
        } else {
            rainNode.gain.setValueAtTime(0, audioCtx.currentTime);
            fireNode.gain.setValueAtTime(0, audioCtx.currentTime);
            soundscapeToggle.classList.remove('playing');
            soundscapeToggle.querySelector('i').className = 'fa-solid fa-volume-xmark';
            soundRunning = false;
            showToast(`<i class="fa-solid fa-volume-xmark"></i> Soundscape muted.`, 'checkout');
        }
    });

    rainSlider.addEventListener('input', () => {
        if (!soundRunning || !rainNode) return;
        rainNode.gain.setValueAtTime(rainSlider.value / 250, audioCtx.currentTime);
    });

    fireSlider.addEventListener('input', () => {
        if (!soundRunning || !fireNode) return;
        fireNode.gain.setValueAtTime(fireSlider.value / 200, audioCtx.currentTime);
    });

    // --- Python Backend Reviews integration ---
    function loadReviews() {
        fetch('/api/review')
        .then(res => res.json())
        .then(reviews => renderReviews(reviews))
        .catch(err => {
            console.error("Failed to load reviews from API, falling back to local storage.", err);
            let localReviews = JSON.parse(localStorage.getItem('cafe_reviews')) || [];
            renderReviews(localReviews);
        });
    }

    function renderReviews(reviews) {
        reviewsFeed.innerHTML = '';
        reviews.slice().reverse().forEach(rev => {
            const card = document.createElement('div');
            card.className = 'review-card';
            
            let starsHTML = '';
            for (let i = 1; i <= 5; i++) {
                starsHTML += `<i class="fa-solid fa-star${i <= rev.rating ? '' : '-o'}"></i>`;
            }

            card.innerHTML = `
                <div class="review-card-header">
                    <span class="review-author">${escapeHTML(rev.name)}</span>
                    <span class="review-stars">${starsHTML}</span>
                </div>
                <p class="review-text">"${escapeHTML(rev.text)}"</p>
            `;
            reviewsFeed.appendChild(card);
        });
    }

    addReviewForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const nameInput = document.getElementById('review-name');
        const textInput = document.getElementById('review-text');
        const ratingInput = document.querySelector('input[name="rating"]:checked');

        if (!nameInput.value || !textInput.value || !ratingInput) return;

        const payload = {
            name: nameInput.value,
            rating: parseInt(ratingInput.value),
            text: textInput.value
        };

        // Post review to backend API
        fetch('/api/review', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                loadReviews();
                showToast(`<i class="fa-solid fa-envelope"></i> Review posted! Thank you.`, 'success');
                addReviewForm.reset();
            } else {
                showToast("Post review error.", "error");
            }
        })
        .catch(err => {
            console.error("Failed to post review to API, saving locally.", err);
            // Local fallback
            let localReviews = JSON.parse(localStorage.getItem('cafe_reviews')) || [];
            localReviews.push(payload);
            localStorage.setItem('cafe_reviews', JSON.stringify(localReviews));
            renderReviews(localReviews);
            showToast(`<i class="fa-solid fa-envelope"></i> Review saved locally!`, 'success');
            addReviewForm.reset();
        });
    });

    function escapeHTML(str) {
        return str.replace(/[&<>'"]/g, 
            tag => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[tag] || tag)
        );
    }

    // --- Inquiry / Contact Form Submission ---
    cafeInquiryForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const payload = {
            name: document.getElementById('inq-name').value,
            email: document.getElementById('inq-email').value,
            subject: document.getElementById('inq-subject').value,
            message: document.getElementById('inq-message').value
        };

        fetch('/api/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                showToast(`<i class="fa-solid fa-paper-plane"></i> Message sent! Our team will connect with you soon.`, 'success');
                cafeInquiryForm.reset();
            } else {
                showToast("Failed to send message.", "error");
            }
        })
        .catch(err => {
            console.error("Failed to post inquiry to API, showing mock confirmation.", err);
            showToast(`<i class="fa-solid fa-paper-plane"></i> Message logged locally!`, 'success');
            cafeInquiryForm.reset();
        });
    });

    // --- Intersection Observer for Scroll Reveals ---
    function observeScrollReveals() {
        const revealElements = document.querySelectorAll('.reveal');
        const observer = new IntersectionObserver((entries, obs) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active');
                    obs.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });

        revealElements.forEach(el => observer.observe(el));
    }

    // --- Dynamic Sparks Particle Canvas Animation ---
    const canvas = document.getElementById('sparks-canvas');
    const ctx = canvas.getContext('2d');
    let particles = [];

    function resizeCanvas() {
        canvas.width = canvas.offsetWidth;
        canvas.height = canvas.offsetHeight;
    }

    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    class SparkParticle {
        constructor() {
            this.reset();
        }

        reset() {
            this.x = Math.random() * canvas.width;
            this.y = canvas.height + Math.random() * 50;
            this.size = Math.random() * 2.5 + 0.5;
            this.speedY = -(Math.random() * 1.5 + 0.5);
            this.speedX = Math.random() * 1 - 0.5;
            this.alpha = Math.random() * 0.7 + 0.3;
            
            const colSel = Math.random();
            if (colSel < 0.5) {
                this.color = `rgba(255, 123, 0, ${this.alpha})`;
            } else if (colSel < 0.8) {
                this.color = `rgba(255, 183, 0, ${this.alpha})`;
            } else {
                this.color = `rgba(255, 60, 0, ${this.alpha})`;
            }
            this.life = Math.random() * 300 + 100;
        }

        update() {
            this.y += this.speedY;
            this.x += this.speedX + Math.sin(this.y / 30) * 0.2;
            this.life--;
            
            if (this.life < 50) {
                this.alpha -= 0.015;
            }

            if (this.y < 0 || this.life <= 0 || this.alpha <= 0) {
                this.reset();
            }
        }

        draw() {
            ctx.save();
            ctx.globalAlpha = this.alpha;
            ctx.fillStyle = this.color;
            ctx.shadowBlur = this.size * 3;
            ctx.shadowColor = 'rgba(255, 123, 0, 0.8)';
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
            ctx.fill();
            ctx.restore();
        }
    }

    function initParticles() {
        const particleCount = Math.min(60, Math.floor(canvas.width / 20));
        particles = [];
        for (let i = 0; i < particleCount; i++) {
            particles.push(new SparkParticle());
        }
    }

    function animateParticles() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        particles.forEach(p => {
            p.update();
            p.draw();
        });
        requestAnimationFrame(animateParticles);
    }

    initParticles();
    animateParticles();
    window.addEventListener('resize', initParticles);

    // --- Init App ---
    renderSpotlight();
    renderMenu(menuData);
    updateCart();
    loadReviews();
});
