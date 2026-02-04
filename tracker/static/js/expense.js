document.getElementById('expenseForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const formData = new FormData(this);

    const response = await fetch('/add_expense/', {
        method: 'POST',
        headers: {
            'X-CSRFToken': formData.get('csrfmiddlewaretoken')
        },
        body: formData
    });

    const data = await response.json();

    document.getElementById('msg').innerText = data.message;
    this.reset();
});