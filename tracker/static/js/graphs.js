
const ctx = document.getElementById('budgetChart').getContext('2d');

new Chart(ctx, {
    type: 'bar',
    data: {
        labels: labels,
        datasets: [
            {
                label: 'Budget',
                data: budgetData,
                backgroundColor: 'rgba(54, 162, 235, 0.7)'
            },
            {
                label: 'Spent',
                data: spentData,
                backgroundColor: 'rgba(255, 99, 132, 0.7)'
            }
        ]
    },
    options: {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true
            }
        }
    }
});
