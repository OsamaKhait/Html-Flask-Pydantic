// Exemple: écouteur sur le formulaire pour une petite validation côté client
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('supplier-form');
    if (form) {
        form.addEventListener('submit', (e) => {
            const name = document.getElementById('name').value.trim();
            if (!name) {
                alert('Le nom du fournisseur est requis.');
                e.preventDefault();
            }
        });
    }
});