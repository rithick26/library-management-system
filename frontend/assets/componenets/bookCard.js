// ================= BOOK CARD COMPONENT =================
function createBookCard(book) {
    const card = document.createElement("div");
    card.className = "book-card fade-in";

    const statusClass = book.available ? "available" : "borrowed";
    const statusText = book.available ? "Available" : "Borrowed";

    card.innerHTML = `
        <h3>${book.title}</h3>
        <p>${book.author} (${book.year})</p>

        <p class="status ${statusClass}">
            ${statusText}
        </p>

        <p>${book.author} (${book.year})</p>
        <p>Category: ${book.category}</p><p>${book.author} (${book.year})</p>
        <p>Category: ${book.category}</p>

        <div class="card-actions">
            <button class="borrow-btn" onclick="handleBorrow(${book.id})">
                Borrow
            </button>

            <button class="return-btn" onclick="handleReturn(${book.id})">
                Return
            </button>

            <button class="delete-btn" onclick="handleDelete(${book.id})">
                Delete
            </button>
        </div>
    `;

    return card;
}