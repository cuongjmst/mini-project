import './style.css';
import { setupCounter } from './counter.js';

document.querySelector('#app').innerHTML = `
  <div>
    <h1>Mini Project</h1>
    <div class="card">
      <button id="counter" type="button"></button>
    </div>
    <p class="read-the-docs">
      Vite + Vanilla JS với quy trình CI/CD tự động
    </p>
  </div>
`;

setupCounter(document.querySelector('#counter'));
