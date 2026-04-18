// ================= RENDER BOOKS =================
function renderBooks(bookList) {
    const container = document.getElementById("bookList");
    container.innerHTML = "";

    if (!bookList || bookList.length === 0) {
        container.innerHTML = `
            <p style="color:white; text-align:center;">
                No books found 📭
            </p>
        `;
        return;
    }

    bookList.forEach(book => {
        const card = createBookCard(book);
        container.appendChild(card);
    });
}


// ================= CREATE BOOK CARD =================
function createBookCard(book) {
    const card = document.createElement("div");
    card.className = "book-card fade-in";

    card.innerHTML = `
        <h3>${book.title}</h3>
        <p>${book.author} (${book.year})</p>

        <p class="status ${book.available ? "available" : "borrowed"}">
            ${book.available ? "Available" : "Borrowed"}
        </p>

        <div class="card-actions">
            <button class="borrow-btn" onclick="borrowBook(${book.id})">
                Borrow
            </button>

            <button class="return-btn" onclick="returnBook(${book.id})">
                Return
            </button>

            <button class="delete-btn" onclick="deleteBook(${book.id})">
                Delete
            </button>
        </div>
    `;

    return card;
}


// ================= LOADER =================
function showLoader(show) {
    const loader = document.getElementById("loader");
    loader.classList.toggle("hidden", !show);
}


// ================= TOAST =================
function showToast(message) {
    const toast = document.getElementById("toast");
    toast.innerText = message;

    toast.classList.remove("hidden");

    setTimeout(() => {
        toast.classList.add("hidden");
    }, 2000);
}


// ================= MODAL =================
function openModal() {
    const modal = document.getElementById("modal");
    modal.classList.remove("hidden");
}

function closeModal() {
    const modal = document.getElementById("modal");
    modal.classList.add("hidden");
}


// ================= CLEAR FORM =================
function clearForm() {
    document.getElementById("title").value = "";
    document.getElementById("author").value = "";
    document.getElementById("year").value = "";
}