// SmartTask — Main JS

// Auto-hide flash messages
document.addEventListener('DOMContentLoaded', () => {
  const flashes = document.querySelectorAll('.flash');
  flashes.forEach(f => {
    setTimeout(() => {
      f.style.transition = 'opacity .5s';
      f.style.opacity = '0';
      setTimeout(() => f.remove(), 500);
    }, 3500);
  });
});

// Edit Modal
function openEdit(id, title, desc, priority, category, status, due_date) {
  document.getElementById('edit-form').action = `/task/update/${id}`;
  document.getElementById('edit-title').value = title;
  document.getElementById('edit-desc').value = desc;
  document.getElementById('edit-priority').value = priority;
  document.getElementById('edit-category').value = category;
  document.getElementById('edit-status').value = status;
  document.getElementById('edit-due').value = due_date;
  document.getElementById('edit-modal').classList.add('active');
}

function closeEdit() {
  document.getElementById('edit-modal').classList.remove('active');
}

// Close modal on overlay click
document.addEventListener('click', (e) => {
  const modal = document.getElementById('edit-modal');
  if (modal && e.target === modal) closeEdit();
});

// Keyboard shortcut: Escape to close modal
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeEdit();
});
