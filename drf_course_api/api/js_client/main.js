const API_URL = "http://localhost:8000/products/";

fetch(API_URL)
  .then(response => {
    if (!response.ok) {
      throw new Error("Failed to fetch: " + response.status);
    }
    return response.json();
  })
  .then(data => {
    const list = document.getElementById("product-list");
    data.forEach(product => {
      const li = document.createElement("li");
      li.innerHTML = `
        <strong>${product.name}</strong> - $${product.price}<br>
        Stock: ${product.stock}<br>
        <em>${product.description}</em>
      `;
      list.appendChild(li);
    });
  })
  .catch(error => {
    console.error("Error fetching data:", error);
  });