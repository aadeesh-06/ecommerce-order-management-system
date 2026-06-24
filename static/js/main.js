function confirmDelete() {
    return confirm("Are you sure you want to delete this record?");
}

function validateRequiredForm() {
    const requiredFields = document.querySelectorAll('[data-required="true"]');
    for (let field of requiredFields) {
        if (field.value.trim() === '') {
            alert('Please fill all required fields.');
            field.focus();
            return false;
        }
    }
    return true;
}
