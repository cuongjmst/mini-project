import './style.css';

/**
 * @param {string} id
 */
function getEl(id) {
  const el = document.getElementById(id);
  if (!el) throw new Error(`Không tìm thấy phần tử với id: ${id}`);
  return el;
}

const modal = getEl('modal');
const toast = getEl('toast');
const loading = getEl('loading');

document.querySelectorAll('.detail-btn').forEach((btn) => {
  btn.addEventListener('click', () => modal.classList.add('is-open'));
});

getEl('close-btn').addEventListener('click', () =>
  modal.classList.remove('is-open')
);

document.querySelectorAll('.copy-btn').forEach((btn) => {
  btn.addEventListener('click', () => {
    toast.classList.add('is-visible');
    setTimeout(() => toast.classList.remove('is-visible'), 2000);
  });
});

getEl('toggle-loading').addEventListener('click', () => {
  loading.classList.toggle('is-active');
});
