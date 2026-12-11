
document.addEventListener("DOMContentLoaded", function () {
    const dateElement = document.getElementById("currentDate");

    if (dateElement) {
        dateElement.textContent = new Date().toLocaleDateString(
            "en-IN",
            {
                day: "numeric",
                month: "short",
                year: "numeric"
            }
        );
    }

    function addTableSearch(inputId, tableId) {
        const searchInput = document.getElementById(inputId);
        const table = document.getElementById(tableId);

        if (!searchInput || !table) {
            return;
        }

        searchInput.addEventListener("input", function () {
            const query = searchInput.value.toLowerCase();

            table.querySelectorAll("tbody tr").forEach(function (row) {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(query) ? "" : "none";
            });
        });
    }

    addTableSearch("studentSearch", "studentsTable");
    addTableSearch("historySearch", "historyTable");
});
