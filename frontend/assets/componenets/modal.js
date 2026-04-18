// ================= MODAL COMPONENT =================

// Open Modal
function openModal() {
    const modal = document.getElementById("modal");
    modal.classList.remove("hidden");

    // Add animation
    const content = modal.querySelector(".modal-content");
    content.classList.add("scale-in");
}


// Close Modal
function closeModal() {
    const modal = document.getElementById("modal");
    modal.classList.add("hidden");

    clearForm();
}


// ================= SUBMIT BOOK =================
async function submitBook() {
    const title = document.getElementById("title").value.trim();
    const author = document.getElementById("author").value.trim();
    const year = document.getElementById("year").value;
    const category = document.getElementById("category").value;

    if (!title || !author || !year || !category) {
        showToast("All fields are required");
        return;
    }

    try {
        await createBook({
            title,
            author,
            year: parseInt(year),
            category
        });

        showToast("Book added successfully ✅");
        closeModal();

        // Refresh list
        loadBooks();
    } catch (error) {
        showToast(error.message || "Error adding book");
    }
}


// ================= CLEAR FORM =================
function clearForm() {
    document.getElementById("title").value = "";
    document.getElementById("author").value = "";
    document.getElementById("year").value = "";
}


// ================= CLOSE ON OUTSIDE CLICK =================
window.addEventListener("click", function (e) {
    const modal = document.getElementById("modal");

    if (e.target === modal) {
        closeModal();
    }
});