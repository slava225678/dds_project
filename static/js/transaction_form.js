document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("transaction-form");

    if (!form) return;

    const categoryUrl = form.dataset.categoryUrl;
    const subcategoryUrl = form.dataset.subcategoryUrl;

    const typeSelect = document.getElementById("id_type");
    const categorySelect = document.getElementById("id_category");
    const subcategorySelect = document.getElementById("id_subcategory");


    function resetSelect(select, placeholder = "---------") {
        select.innerHTML = "";
        const option = document.createElement("option");
        option.value = "";
        option.textContent = placeholder;
        select.appendChild(option);
    }


    function fillSelect(select, data) {
        data.forEach(item => {
            const option = document.createElement("option");
            option.value = item.id;
            option.textContent = item.name;
            select.appendChild(option);
        });
    }


    async function loadCategories(selected = "") {
        resetSelect(categorySelect);
        resetSelect(subcategorySelect);
        if (!typeSelect.value)
            return;
        const response = await fetch(
            `${categoryUrl}?type=${typeSelect.value}`
        );
        const data = await response.json();
        fillSelect(categorySelect, data);
        if (selected)
            categorySelect.value = selected;

    }


    async function loadSubcategories(selected = "") {
        resetSelect(subcategorySelect);
        if (!categorySelect.value)
            return;
        const response = await fetch(
            `${subcategoryUrl}?category=${categorySelect.value}`
        );
        const data = await response.json();
        fillSelect(subcategorySelect, data);
        if (selected)
            subcategorySelect.value = selected;
    }


    typeSelect.addEventListener("change", async () => {
        await loadCategories();
    });

    categorySelect.addEventListener("change", async () => {
        await loadSubcategories();
    });

    const selectedCategory = categorySelect.value;
    const selectedSubcategory = subcategorySelect.value;
    loadCategories(selectedCategory)
        .then(() => loadSubcategories(selectedSubcategory));
});