
const API_URL = "http://127.0.0.1:8000";

// HTML elements
const productTableBody = document.getElementById("productTableBody");
const productForm = document.getElementById("productForm");
const productModal = document.getElementById("productModal");

const modalTitle = document.getElementById("modalTitle");
const saveButton = document.getElementById("saveButton");

const productName = document.getElementById("productName");
const productPrice = document.getElementById("productPrice");
const productQuantity = document.getElementById("productQuantity");

const formError = document.getElementById("formError");
const toast = document.getElementById("toast");

const totalProducts = document.getElementById("totalProducts");
const totalStock = document.getElementById("totalStock");
const lowStock = document.getElementById("lowStock");

const connectionDot = document.getElementById("connectionDot");
const connectionText = document.getElementById("connectionText");

// Stores the ID of the product currently being edited.
// null means we are creating a new product.
let editingProductId = null;


// Show a notification
function showToast(message) {
    toast.textContent = message;
    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 2500);
}


// Handle API errors
async function getErrorMessage(response) {
    try {
        const data = await response.json();
        return data.detail || data.message || "Something went wrong.";
    } catch {
        return "Unable to process the server response.";
    }
}


// Update backend connection indicator
function setConnectionStatus(isConnected) {
    connectionDot.classList.toggle("online", isConnected);
    connectionDot.classList.toggle("offline", !isConnected);

    connectionText.textContent = isConnected
        ? "Backend Connected"
        : "Backend Disconnected";
}


// Fetch all products from FastAPI
async function loadProducts() {
    try {
        const response = await fetch(`${API_URL}/products`);

        if (!response.ok) {
            throw new Error(await getErrorMessage(response));
        }

        const products = await response.json();

        setConnectionStatus(true);

        displayProducts(products);
        updateDashboard(products);

    } catch (error) {
        setConnectionStatus(false);

        productTableBody.innerHTML = `
            <tr>
                <td colspan="6" class="empty-message">
                    Unable to load products. Check whether FastAPI is running.
                </td>
            </tr>
        `;

        console.error("GET Error:", error);
        showToast("Could not connect to the backend.");
    }
}


// Display products in the HTML table
function displayProducts(products) {
    productTableBody.innerHTML = "";

    if (products.length === 0) {
        productTableBody.innerHTML = `
            <tr>
                <td colspan="6" class="empty-message">
                    No products found. Add your first product.
                </td>
            </tr>
        `;
        return;
    }

    products.forEach(product => {
        const row = document.createElement("tr");

        // Product status
        let statusText = "In Stock";
        let statusClass = "in-stock";

        if (product.quantity === 0) {
            statusText = "Out of Stock";
            statusClass = "out-stock";
        } else if (product.quantity <= 5) {
            statusText = "Low Stock";
            statusClass = "low-stock";
        }

        // Create table cells safely using textContent
        const idCell = document.createElement("td");
        idCell.textContent = product.id;

        const nameCell = document.createElement("td");
        nameCell.textContent = product.name;
        nameCell.classList.add("product-name");

        const priceCell = document.createElement("td");
        priceCell.textContent = `₹${Number(product.price).toLocaleString("en-IN")}`;

        const quantityCell = document.createElement("td");
        quantityCell.textContent = product.quantity;

        const statusCell = document.createElement("td");
        const statusBadge = document.createElement("span");
        statusBadge.textContent = statusText;
        statusBadge.classList.add("status", statusClass);
        statusCell.appendChild(statusBadge);

        // Action buttons
        const actionCell = document.createElement("td");
        const actionButtons = document.createElement("div");
        actionButtons.classList.add("action-buttons");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.classList.add("action-button", "edit-button");
        editButton.addEventListener("click", () => editProduct(product));

        const stockButton = document.createElement("button");
        stockButton.textContent = "Stock";
        stockButton.classList.add("action-button", "stock-button");
        stockButton.addEventListener("click", () => updateStock(product));

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.classList.add("action-button", "delete-button");
        deleteButton.addEventListener("click", () => deleteProduct(product.id));

        actionButtons.append(editButton, stockButton, deleteButton);
        actionCell.appendChild(actionButtons);

        row.append(
            idCell,
            nameCell,
            priceCell,
            quantityCell,
            statusCell,
            actionCell
        );

        productTableBody.appendChild(row);
    });
}


// Update dashboard statistics
function updateDashboard(products) {
    const total = products.length;

    const stock = products.reduce(
        (sum, product) => sum + product.quantity,
        0
    );

    const lowStockCount = products.filter(
        product => product.quantity <= 5
    ).length;

    totalProducts.textContent = total;
    totalStock.textContent = stock;
    lowStock.textContent = lowStockCount;
}


// Open the product modal
function openModal() {
    productModal.classList.add("show");
    formError.textContent = "";
}


// Close the product modal
function closeModal() {
    productModal.classList.remove("show");
    productForm.reset();
    editingProductId = null;
    formError.textContent = "";
}


// Prepare the form for adding a product
function openAddProductForm() {
    editingProductId = null;

    productForm.reset();

    modalTitle.textContent = "Add New Product";
    saveButton.textContent = "Save Product";

    openModal();
}


// Prepare the form for editing a product
function editProduct(product) {
    editingProductId = product.id;

    productName.value = product.name;
    productPrice.value = product.price;
    productQuantity.value = product.quantity;

    modalTitle.textContent = "Edit Product";
    saveButton.textContent = "Update Product";

    openModal();
}


// Create a new product using POST
async function createProduct(productData) {
    const response = await fetch(`${API_URL}/products`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(productData)
    });

    if (!response.ok) {
        throw new Error(await getErrorMessage(response));
    }

    return response.json();
}


// Replace a product using PUT
async function replaceProduct(productId, productData) {
    const response = await fetch(`${API_URL}/products/${productId}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(productData)
    });

    if (!response.ok) {
        throw new Error(await getErrorMessage(response));
    }

    return response.json();
}


// Handle form submission
productForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const productData = {
        name: productName.value.trim(),
        price: Number(productPrice.value),
        quantity: Number(productQuantity.value)
    };

    if (
        !productData.name ||
        !Number.isFinite(productData.price) ||
        !Number.isInteger(productData.quantity) ||
        productData.price <= 0 ||
        productData.quantity < 0
    ) {
        formError.textContent = "Enter a valid name, positive price and whole-number quantity.";
        return;
    }

    try {
        saveButton.disabled = true;
        saveButton.textContent = "Saving...";

        if (editingProductId === null) {
            await createProduct(productData);
            showToast("Product added successfully!");
        } else {
            await replaceProduct(editingProductId, productData);
            showToast("Product updated successfully!");
        }

        closeModal();
        await loadProducts();

    } catch (error) {
        formError.textContent = error.message;
    } finally {
        saveButton.disabled = false;
        saveButton.textContent =
            editingProductId === null ? "Save Product" : "Update Product";
    }
});


// Update only the quantity using PATCH
async function updateStock(product) {
    const newQuantity = prompt(
        `Current quantity: ${product.quantity}\nEnter the new quantity:`,
        product.quantity
    );

    if (newQuantity === null) {
        return;
    }

    const quantity = Number(newQuantity);

    if (
        newQuantity.trim() === "" ||
        !Number.isInteger(quantity) ||
        quantity < 0
    ) {
        showToast("Enter a valid whole-number quantity.");
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/products/${product.id}`,
            {
                method: "PATCH",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    quantity: quantity
                })
            }
        );

        if (!response.ok) {
            throw new Error(await getErrorMessage(response));
        }

        showToast("Stock updated successfully!");
        await loadProducts();

    } catch (error) {
        console.error("PATCH Error:", error);
        showToast(error.message);
    }
}


// Delete a product using DELETE
async function deleteProduct(productId) {
    const confirmed = confirm(
        "Are you sure you want to delete this product?"
    );

    if (!confirmed) {
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/products/${productId}`,
            {
                method: "DELETE"
            }
        );

        if (!response.ok) {
            throw new Error(await getErrorMessage(response));
        }

        showToast("Product deleted successfully!");
        await loadProducts();

    } catch (error) {
        console.error("DELETE Error:", error);
        showToast(error.message);
    }
}


// Button event listeners
document.getElementById("addProductButton")
    .addEventListener("click", openAddProductForm);

document.getElementById("closeModalButton")
    .addEventListener("click", closeModal);

document.getElementById("cancelButton")
    .addEventListener("click", closeModal);

document.getElementById("refreshButton")
    .addEventListener("click", loadProducts);


// Close modal when clicking outside it
productModal.addEventListener("click", function(event) {
    if (event.target === productModal) {
        closeModal();
    }
});


// Load products when the page opens
loadProducts();
