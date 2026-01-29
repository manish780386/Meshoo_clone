document.addEventListener("DOMContentLoaded", () => {

  // ---------- COMMON FUNCTION ----------
  function loadProducts(url, containerId, cardClass, templateFn) {
    fetch(url)
      .then(res => res.json())
      .then(data => {
        const container = document.getElementById(containerId);
        container.innerHTML = "";

        data.forEach(item => {
          const div = document.createElement("div");
          div.className = cardClass;
          div.innerHTML = templateFn(item);
          container.appendChild(div);
        });
      })
      .catch(err => console.error(`API Error (${containerId}):`, err));
  }

  // ---------- HOME & KITCHEN ----------
  loadProducts(
    "http://127.0.0.1:8000/mesho/home-and-kitchen",
    "homeandkitchencontainer",
    "product-item",
    (item) => `
      <img src="${item.poster}" alt="${item.title}">
      <h3>${item.title}</h3>
      <p>${item.description}</p>
      <p>
        ₹${item.price}
        <span class="mrp">₹${item.mrp}</span>
        <span class="discount">${item.discount}</span>
      </p>
    `
  );

  // ---------- KURTI ----------
  loadProducts(
    "http://127.0.0.1:8000/mesho/kurti",
    "kurtiContainer",
    "kurti-card",
    (item) => `
      <img src="${item.poster}" alt="${item.title}">
      <h3>${item.title}</h3>
      <p class="desc">${item.description}</p>
      <p class="price">
        ₹${item.price}
        <span class="mrp">₹${item.mrp}</span>
        <span class="discount">${item.discount}</span>
      </p>
      <p class="meta">
        Fabric: ${item.fabric} | Color: ${item.color}
      </p>
    `
  );

  // ---------- SAREE & LEHENGA ----------
  loadProducts(
    "http://127.0.0.1:8000/mesho/saree-lehenga",
    "sareeContainer",
    "saree-card",
    (item) => `
      <img src="${item.poster}" alt="${item.title}">
      <h3>${item.title}</h3>
      <p class="desc">${item.description}</p>
      <p class="price">
        ₹${item.price}
        <span class="mrp">₹${item.mrp}</span>
        <span class="discount">${item.discount}</span>
      </p>
      <p class="meta">
        Fabric: ${item.fabric} | Color: ${item.color}
      </p>
    `
  );

  // ---------- WOMEN WESTERN ----------
  loadProducts(
    "http://127.0.0.1:8000/mesho/Women-Western",
    "westernContainer",
    "western-card",
    (item) => `
      <img src="${item.poster}" alt="${item.title}">
      <h3>${item.title}</h3>
      <p class="desc">${item.description}</p>
      <p class="price">
        ₹${item.price}
        <span class="mrp">₹${item.mrp}</span>
        <span class="discount">${item.discount}</span>
      </p>
      <p class="meta">
        Fabric: ${item.fabric} | Color: ${item.color}
      </p>
      <div class="sizes">
        ${item.size.map(s => `<span>${s}</span>`).join("")}
      </div>
    `
  );


   // ---------- MENS WEAR ----------
  loadProducts(
    "http://127.0.0.1:8000/mesho/mens-item",
    "menscontainer",
    "western-card",
    (item) => `
      <img src="${item.poster}" alt="${item.title}">
      <h3>${item.title}</h3>
      <p class="desc">${item.category}</p>
      <p class="price">
        ₹${item.price}
        <span class="mrp">₹${item.mrp}</span>
        <span class="discount">${item.discount}</span>
      </p>
      
      <div class="sizes">
        ${item.size.map(s => `<span>${s}</span>`).join("")}
      </div>
    `
  );


   // ---------- KIDS AND TOY API ----------
  loadProducts(
    "http://127.0.0.1:8000/mesho/kids-and-toy",
    "kidstoycontainer",
    "kids-card",
    (item) => `
      <img src="${item.poster}" alt="${item.title}">
      <h3>${item.title}</h3>
      <p class="desc">${item.description}</p>
      <p class="price">
        ₹${item.price}
        <span class="mrp">₹${item.mrp}</span>
        <span class="discount">${item.discount}</span>
      </p>
     
      
    `
  );


   // ----------  beauty-and-health API ----------
  loadProducts(
    "http://127.0.0.1:8000/mesho/beauty-and-health",
    "beautycontanier",
    "beauty-card",
    (item) => `
      <img src="${item.poster}" alt="${item.title}">
      <h3>${item.title}</h3>
      <p class="desc">${item.description}</p>
      <p class="price">
        ₹${item.price}
        <span class="mrp">₹${item.mrp}</span>
        <span class="discount">${item.discount}</span>
      </p>
     
      
    `
  );




});
  