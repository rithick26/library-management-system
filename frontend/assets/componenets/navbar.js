// ================= NAVBAR COMPONENT =================
function renderNavbar() {
    const navbar = document.querySelector(".navbar");

    navbar.innerHTML = `
        <div class="nav-left">
            <h1>📚 Library System</h1>
        </div>

        <div class="nav-right">
            <button id="addBookBtn">+ Add Book</button>
        </div>
    `;

    attachNavbarEvents();
}


// ================= EVENTS =================
function attachNavbarEvents() {
    const addBtn = document.getElementById("addBookBtn");

    if (addBtn) {
        addBtn.addEventListener("click", openModal);
    }
}