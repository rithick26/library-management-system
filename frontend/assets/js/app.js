const API_URL = "http://127.0.0.1:8001/books/";

let books = [];
let filteredBooks = [];

// ================= INIT =================
document.addEventListener("DOMContentLoaded", () => {
    loadBooks();
    setupEventListeners();
});


// ================= LOAD BOOKS =================
async function loadBooks() {
    showLoader(true);

    try {
        const response = await fetch(API_URL);
        books = await response.json();
        filteredBooks = books;

        renderBooks(filteredBooks);
    } catch (error) {
        showToast("Error loading books");
    }

    showLoader(false);
}


// ================= ADD BOOK =================
async function submitBook() {
    const title = document.getElementById("title").value;
    const author = document.getElementById("author").value;
    const year = document.getElementById("year").value;
    const category = document.getElementById("category").value;

    if (!title || !author || !year || !category) {
        showToast("All fields required");
        return;
    }

    try {
        const res = await fetch(API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ title, author, year, category})
        });

        if (res.status === 409) {
            showToast("Duplicate book!");
            return;
        }

        closeModal();
        showToast("Book added!");

        loadBooks();
    } catch {
        showToast("Error adding book");
    }
}


// ================= BORROW =================
async function borrowBook(id) {
    try {
        const res = await fetch(`${API_URL}/${id}/borrow`, {
            method: "POST"
        });

        if (res.status === 409) {
            showToast("Already borrowed");
            return;
        }

        loadBooks();
    } catch {
        showToast("Error borrowing book");
    }
}


// ================= RETURN =================
async function returnBook(id) {
    try {
        const res = await fetch(`${API_URL}/${id}/return`, {
            method: "POST"
        });

        if (res.status === 409) {
            showToast("Already available");
            return;
        }

        loadBooks();
    } catch {
        showToast("Error returning book");
    }
}


// ================= DELETE =================
async function deleteBook(id) {
    if (!confirm("Delete this book?")) return;

    try {
        await fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        showToast("Book deleted");
        loadBooks();
    } catch {
        showToast("Error deleting book");
    }
}


// ================= SEARCH =================
function handleSearch() {
    const query = document.getElementById("searchInput").value.toLowerCase();

    filteredBooks = books.filter(book =>
        book.title.toLowerCase().includes(query) ||
        book.author.toLowerCase().includes(query)
    );

    renderBooks(filteredBooks);
}


// ================= FILTER =================
function handleFilter() {
    const value = document.getElementById("filterAvailability").value;

    if (value === "") {
        filteredBooks = books;
    } else {
        const isAvailable = value === "true";
        filteredBooks = books.filter(b => b.available === isAvailable);
    }

    renderBooks(filteredBooks);
}


// ================= EVENT LISTENERS =================
function setupEventListeners() {
    document.getElementById("addBookBtn")
        .addEventListener("click", openModal);

    document.getElementById("searchInput")
        .addEventListener("input", handleSearch);

    document.getElementById("filterAvailability")
        .addEventListener("change", handleFilterChange);
    
    document.getElementById("filterCategory")
        .addEventListener("change", handleCategoryChange);
    
    document.getElementById("submitBookBtn")
        .addEventListener("click", submitBook);
}


// ================= MODAL =================
function openModal() {
    document.getElementById("modal").classList.remove("hidden");
}

function closeModal() {
    document.getElementById("modal").classList.add("hidden");
}


// ================= UI HELPERS =================
function showLoader(show) {
    const loader = document.getElementById("loader");
    loader.classList.toggle("hidden", !show);
}

function showToast(message) {
    const toast = document.getElementById("toast");
    toast.innerText = message;

    toast.classList.remove("hidden");

    setTimeout(() => {
        toast.classList.add("hidden");
    }, 2000);
}


// ================= RENDER =================
function renderBooks(bookList) {
    const container = document.getElementById("bookList");
    container.innerHTML = "";

    if (bookList.length === 0) {
        container.innerHTML = "<p style='color:white;'>No books found</p>";
        return;
    }

    bookList.forEach(book => {
        const card = document.createElement("div");
        card.className = "book-card fade-in";

        card.innerHTML = `
            <h3>${book.title}</h3>
            <p class="meta">
                <span class="author">${book.author}</span>
                <span class="year">(${book.year})</span>
            </p>
            
            <p class="category">${book.category}</p>
            <p class="status ${book.available ? "available" : "borrowed"}">
                ${book.available ? "Available" : "Borrowed"}
            </p>

            <div class="card-actions">
                <button class="borrow-btn" onclick="borrowBook(${book.id})">Borrow</button>
                <button class="return-btn" onclick="returnBook(${book.id})">Return</button>
                <button class="delete-btn" onclick="deleteBook(${book.id})">Delete</button>
            </div>
        `;

        container.appendChild(card);
    });
}