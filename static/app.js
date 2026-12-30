const tableBody = document.querySelector("#customers-table-body");
const statusMessage = document.querySelector("#status-message");
const form = document.querySelector("#customer-form");
const formTitle = document.querySelector("#form-title");
const customerIdInput = document.querySelector("#customer-id");
const saveButton = document.querySelector("#save-button");
const cancelButton = document.querySelector("#cancel-button");
const registrationForm = document.querySelector("#registration-form");
const registrationClearButton = document.querySelector("#registration-clear-button");
const registrationStatus = document.querySelector("#registration-status");
const API_BASE = window.location.protocol === "file:"
    ? "http://127.0.0.1:8000"
    : "";

function showSection(sectionId) {
    document.querySelectorAll(".page-section").forEach((section) => {
        section.classList.toggle("hidden", section.id !== sectionId);
    });

    document.querySelectorAll(".nav-button").forEach((button) => {
        button.classList.toggle("active", button.dataset.section === sectionId);
    });

    const titles = {
        "customers-section": "Customers",
        "form-section": "Add customer",
        "registration-section": "Registration",
    };
    document.querySelector("#page-title").textContent = titles[sectionId];
}

function setStatus(message, isError = false) {
    statusMessage.textContent = message;
    statusMessage.style.color = isError ? "#dc2626" : "#64748b";
}

function setRegistrationStatus(message, isError = false) {
    registrationStatus.textContent = message;
    registrationStatus.style.color = isError ? "#dc2626" : "#64748b";
}

async function apiRequest(url, options = {}) {
    const response = await fetch(`${API_BASE}${url}`, options);
    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(data.detail || "Request failed");
    }

    return data;
}

function resetForm() {
    form.reset();
    customerIdInput.value = "";
    formTitle.textContent = "Add Customer";
    saveButton.textContent = "Create Customer";
    cancelButton.classList.add("hidden");
    document.querySelector("#password").required = true;
}

async function loadCustomers() {
    try {
        setStatus("Loading customers...");
        const customers = await apiRequest("/api/customers");
        tableBody.replaceChildren();

        if (customers.length === 0) {
            tableBody.innerHTML = '<tr><td colspan="5">No customers found.</td></tr>';
        } else {
            customers.forEach((customer) => {
                const row = document.createElement("tr");
                row.innerHTML = `
                    <td>${customer.id}</td>
                    <td>${escapeHtml(customer.firstname)}</td>
                    <td>${escapeHtml(customer.lastname)}</td>
                    <td>${escapeHtml(customer.emailid)}</td>
                    <td>
                        <button class="action-button edit-button" type="button" data-id="${customer.id}">Edit</button>
                        <button class="action-button delete-button" type="button" data-id="${customer.id}">Delete</button>
                    </td>
                `;
                tableBody.appendChild(row);
            });
        }

        document.querySelector("#customer-count").textContent = customers.length;
        setStatus(`${customers.length} customer(s) loaded.`);
    } catch (error) {
        setStatus(error.message, true);
    }
}

function escapeHtml(value) {
    const element = document.createElement("span");
    element.textContent = value;
    return element.innerHTML;
}

async function editCustomer(customerId) {
    try {
        const customer = await apiRequest(`/api/customers/${customerId}`);
        customerIdInput.value = customer.id;
        document.querySelector("#firstname").value = customer.firstname;
        document.querySelector("#lastname").value = customer.lastname;
        document.querySelector("#emailid").value = customer.emailid;
        document.querySelector("#password").value = "";
        document.querySelector("#password").required = false;
        formTitle.textContent = "Edit Customer";
        saveButton.textContent = "Update Customer";
        cancelButton.classList.remove("hidden");
        showSection("form-section");
    } catch (error) {
        setStatus(error.message, true);
    }
}

async function deleteCustomer(customerId) {
    if (!window.confirm("Delete this customer?")) {
        return;
    }

    try {
        await apiRequest(`/api/customers/${customerId}`, { method: "DELETE" });
        await loadCustomers();
        setStatus("Customer deleted successfully.");
    } catch (error) {
        setStatus(error.message, true);
    }
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const customerId = customerIdInput.value;
    const password = document.querySelector("#password").value;
    const payload = {
        firstname: document.querySelector("#firstname").value.trim(),
        lastname: document.querySelector("#lastname").value.trim(),
        emailid: document.querySelector("#emailid").value.trim(),
    };

    if (password) {
        payload.password = password;
    }

    if (customerId) {
        delete payload.password;
        if (password) {
            payload.password = password;
        }
    } else {
        payload.password = password;
    }

    try {
        if (customerId) {
            await apiRequest(`/api/customers/${customerId}`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload),
            });
            setStatus("Customer updated successfully.");
        } else {
            await apiRequest("/api/customers", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload),
            });
            setStatus("Customer created successfully.");
        }

        resetForm();
        await loadCustomers();
        showSection("customers-section");
    } catch (error) {
        setStatus(error.message, true);
    }
});

registrationForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const password = document.querySelector("#register-password").value;
    const confirmPassword = document.querySelector("#register-confirm-password").value;

    if (password !== confirmPassword) {
        setRegistrationStatus("Passwords do not match.", true);
        return;
    }

    const payload = {
        firstname: document.querySelector("#register-firstname").value.trim(),
        lastname: document.querySelector("#register-lastname").value.trim(),
        emailid: document.querySelector("#register-emailid").value.trim(),
        password,
    };

    try {
        await apiRequest("/api/customers", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
        });

        registrationForm.reset();
        setRegistrationStatus("Customer registered successfully.");
        await loadCustomers();
    } catch (error) {
        setRegistrationStatus(error.message, true);
    }
});

registrationClearButton.addEventListener("click", () => {
    registrationForm.reset();
    setRegistrationStatus("");
});

document.querySelectorAll(".nav-button").forEach((button) => {
    button.addEventListener("click", () => {
        if (button.dataset.section === "form-section") {
            resetForm();
        }
        showSection(button.dataset.section);
    });
});

document.querySelector(".topbar-button").addEventListener("click", (event) => {
    showSection(event.currentTarget.dataset.section);
});

document.querySelector("#refresh-button").addEventListener("click", loadCustomers);

cancelButton.addEventListener("click", () => {
    resetForm();
    showSection("customers-section");
});

tableBody.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) {
        return;
    }

    const customerId = button.dataset.id;
    if (button.classList.contains("edit-button")) {
        editCustomer(customerId);
    } else if (button.classList.contains("delete-button")) {
        deleteCustomer(customerId);
    }
});

loadCustomers();
