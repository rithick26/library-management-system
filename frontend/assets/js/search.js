// ================= SEARCH STATE =================
let searchQuery = "";


// ================= HANDLE SEARCH =================
function handleSearchInput() {
    searchQuery = document
        .getElementById("searchInput")
        .value
        .toLowerCase();

    applySearchAndFilters();
}


// ================= APPLY SEARCH + FILTER =================
function applySearchAndFilters() {
    let result = [...books];

    // 🔍 SEARCH
    if (searchQuery) {
        result = result.filter(book =>
            book.title.toLowerCase().includes(searchQuery) ||
            book.author.toLowerCase().includes(searchQuery)
        );
    }

    // 🎛️ FILTER (reuse from filters.js)
    if (typeof filterState !== "undefined" && filterState.availability !== "") {
        const isAvailable = filterState.availability === "true";

        result = result.filter(book => book.available === isAvailable);
    }

    filteredBooks = result;
    renderBooks(filteredBooks);
}


// ================= CLEAR SEARCH =================
function clearSearch() {
    searchQuery = "";
    document.getElementById("searchInput").value = "";

    applySearchAndFilters();
}