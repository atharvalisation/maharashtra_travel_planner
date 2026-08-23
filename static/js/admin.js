// Admin Dashboard & Table Search Analytics
document.addEventListener('DOMContentLoaded', () => {
  // Table Search Filter
  const searchInput = document.getElementById('table-search-input');
  if (searchInput) {
    searchInput.addEventListener('keyup', () => {
      const filter = searchInput.value.toLowerCase();
      const rows = document.querySelectorAll('.data-table tbody tr');
      rows.forEach(row => {
        const text = row.textContent.toLowerCase();
        row.style.display = text.includes(filter) ? '' : 'none';
      });
    });
  }
});
