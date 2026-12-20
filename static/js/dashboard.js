
// =====================================
// PRODUCT SEARCH
// =====================================

const searchInput = document.getElementById("productSearch");
const sortSelect = document.getElementById("productSort");
const productTable = document.getElementById("productTableBody");
const noProducts = document.getElementById("noProducts");

function updateProductTable() {

    const searchText = searchInput.value.toLowerCase();
    const sortValue = sortSelect.value;

    const rows = Array.from(
        productTable.querySelectorAll(".product-row")
    );

    // Filter products by name
    let visibleRows = rows.filter(row => {
        const name = row.dataset.name.toLowerCase();
        return name.includes(searchText);
    });

    // Sort filtered products
    visibleRows.sort((a, b) => {

        const revenueA = Number(a.dataset.revenue);
        const revenueB = Number(b.dataset.revenue);

        const quantityA = Number(a.dataset.quantity);
        const quantityB = Number(b.dataset.quantity);

        const nameA = a.dataset.name.toLowerCase();
        const nameB = b.dataset.name.toLowerCase();

        switch (sortValue) {

            case "revenue-asc":
                return revenueA - revenueB;

            case "quantity-desc":
                return quantityB - quantityA;

            case "name-asc":
                return nameA.localeCompare(nameB);

            default:
                return revenueB - revenueA;
        }
    });

    // Display sorted results
    rows.forEach(row => row.remove());

    visibleRows.forEach(row => {
        productTable.appendChild(row);
    });

    noProducts.hidden = visibleRows.length !== 0;
}

searchInput.addEventListener("input", updateProductTable);
sortSelect.addEventListener("change", updateProductTable);


// =====================================
// SALES TREND CHART
// =====================================

const salesCanvas = document.getElementById("salesChart");

new Chart(salesCanvas, {

    type: "line",

    data: {
        labels: salesDates,

        datasets: [{
            label: "Revenue",
            data: salesRevenue,

            borderColor: "#9b75ff",
            backgroundColor: "rgba(139, 92, 246, 0.13)",

            borderWidth: 3,
            fill: true,
            tension: 0.4,

            pointRadius: 4,
            pointHoverRadius: 7,
            pointBackgroundColor: "#b99aff"
        }]
    },

    options: {

        responsive: true,
        maintainAspectRatio: false,

        interaction: {
            intersect: false,
            mode: "index"
        },

        plugins: {

            legend: {
                display: false
            },

            tooltip: {
                callbacks: {
                    label: function(context) {
                        return " Revenue: ₹" +
                            Number(context.raw).toLocaleString("en-IN");
                    }
                }
            }
        },

        scales: {

            x: {
                grid: {
                    display: false
                },

                ticks: {
                    color: "#9295aa",
                    maxTicksLimit: 7
                }
            },

            y: {
                beginAtZero: true,

                grid: {
                    color: "#25283a"
                },

                ticks: {
                    color: "#9295aa",

                    callback: function(value) {
                        return "₹" +
                            Number(value).toLocaleString("en-IN");
                    }
                }
            }
        }
    }
});


// =====================================
// CATEGORY DOUGHNUT CHART
// =====================================

const categoryCanvas = document.getElementById("categoryChart");

new Chart(categoryCanvas, {

    type: "doughnut",

    data: {

        labels: categoryNames,

        datasets: [{

            data: categoryRevenue,

            backgroundColor: [
                "#9871f5",
                "#39b6a5",
                "#f0a45d",
                "#5c9df5"
            ],

            borderWidth: 0,
            hoverOffset: 8
        }]
    },

    options: {

        responsive: true,
        maintainAspectRatio: false,

        plugins: {

            tooltip: {
                callbacks: {
                    label: function(context) {

                        const amount = Number(context.raw)
                            .toLocaleString("en-IN");

                        return " " + context.label + ": ₹" + amount;
                    }
                }
            },

            legend: {
                position: "bottom",

                labels: {
                    color: "#c4c5d1",
                    padding: 18,
                    usePointStyle: true
                }
            }
        },

        cutout: "68%"
    }
});


// =====================================
// DATE RANGE VALIDATION
// =====================================

const startDateInput = document.getElementById("start_date");
const endDateInput = document.getElementById("end_date");

function validateDateRange() {

    if (startDateInput.value) {
        endDateInput.min = startDateInput.value;
    } else {
        endDateInput.removeAttribute("min");
    }

    if (endDateInput.value) {
        startDateInput.max = endDateInput.value;
    } else {
        startDateInput.removeAttribute("max");
    }
}

startDateInput.addEventListener("change", validateDateRange);
endDateInput.addEventListener("change", validateDateRange);

validateDateRange();
