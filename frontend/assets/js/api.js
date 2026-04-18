const BASE_URL = "http://127.0.0.1:8001/books";


// ================= GET ALL BOOKS =================
async function fetchBooks(params = {}) {
    try {
        let url = BASE_URL;

        // Build query params (search, filter, pagination)
        const query = new URLSearchParams(params).toString();
        if (query) {
            url += `?${query}`;
        }

        const res = await fetch(url);

        if (!res.ok) throw new Error("Failed to fetch books");

        return await res.json();
    } catch (error) {
        console.error(error);
        return [];
    }
}


// ================= CREATE BOOK =================
async function createBook(data) {
    try {
        const res = await fetch(BASE_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        if (res.status === 409) {
            throw new Error("Duplicate book");
        }

        return await res.json();
    } catch (error) {
        console.error(error);
        throw error;
    }
}


// ================= UPDATE BOOK =================
async function updateBook(id, data) {
    try {
        const res = await fetch(`${BASE_URL}/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        return await res.json();
    } catch (error) {
        console.error(error);
    }
}


// ================= DELETE BOOK =================
async function deleteBookAPI(id) {
    try {
        const res = await fetch(`${BASE_URL}/${id}`, {
            method: "DELETE"
        });

        return await res.json();
    } catch (error) {
        console.error(error);
    }
}


// ================= BORROW BOOK =================
async function borrowBookAPI(id) {
    try {
        const res = await fetch(`${BASE_URL}/${id}/borrow`, {
            method: "POST"
        });

        if (res.status === 409) {
            throw new Error("Already borrowed");
        }

        return await res.json();
    } catch (error) {
        console.error(error);
        throw error;
    }
}


// ================= RETURN BOOK =================
async function returnBookAPI(id) {
    try {
        const res = await fetch(`${BASE_URL}/${id}/return`, {
            method: "POST"
        });

        if (res.status === 409) {
            throw new Error("Already available");
        }

        return await res.json();
    } catch (error) {
        console.error(error);
        throw error;
    }
}