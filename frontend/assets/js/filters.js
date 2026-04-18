// ================= FILTER STATE =================
let filterState = {
    availability: "",
    category:""
};


// ================= APPLY FILTERS =================
function applyFilters() {
    let result = [...books];

    // Filter by availability
    if (filterState.availability !== "") {
        const isAvailable = filterState.availability === "true";

        result = result.filter(book => book.available === isAvailable);
    }

    // Filter by category
    if (filterState.category !== "") {
        result = result.filter(book => book.category === filterState.category);
    }

    // Apply search also (combine both)
    const searchQuery = document.getElementById("searchInput").value.toLowerCase();

    if (searchQuery) {
        result = result.filter(book =>
            book.title.toLowerCase().includes(searchQuery) ||
            book.author.toLowerCase().includes(searchQuery)
        );
    }

    filteredBooks = result;
    renderBooks(filteredBooks);
}


// ================= HANDLE FILTER CHANGE =================
function handleFilterChange() {
    const value = document.getElementById("filterAvailability").value;

    filterState.availability = value;

    applyFilters();
}


function handleCategoryChange() {
    const value = document.getElementById("filterCategory").value;
    filterState.category = value;
    applyFilters();
}

// ================= RESET FILTERS =================
function resetFilters() {
    filterState = {
        availability: ""
    };

    document.getElementById("filterAvailability").value = "";

    applyFilters();
}