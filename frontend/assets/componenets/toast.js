// ================= TOAST COMPONENT =================

let toastTimeout;


// Show Toast
function showToast(message, type = "info") {
    const toast = document.getElementById("toast");

    // Clear previous timeout
    clearTimeout(toastTimeout);

    // Set message
    toast.innerText = message;

    // Remove old classes
    toast.classList.remove("hidden", "success", "error", "info");

    // Add type class
    toast.classList.add(type);

    // Show toast
    toast.classList.remove("hidden");

    // Auto hide after 2.5s
    toastTimeout = setTimeout(() => {
        toast.classList.add("hidden");
    }, 2500);
}