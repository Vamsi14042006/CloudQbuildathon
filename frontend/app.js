const API_BASE = window.API_BASE || 'http://localhost:8000';

async function renderAudits() {
  const response = await fetch(`${API_BASE}/api/audits`);
  const audits = await response.json();

  const tableBody = document.querySelector('#audit-table tbody');
  tableBody.innerHTML = audits
    .map(
      (item) => `
      <tr>
        <td>${item.id}</td>
        <td>${item.service}</td>
        <td>${item.severity.toUpperCase()}</td>
        <td>${item.finding}</td>
        <td>${item.remediated ? 'Yes' : 'No'}</td>
      </tr>`
    )
    .join('');
}

async function renderControls() {
  const response = await fetch(`${API_BASE}/api/compliance/status`);
  const report = await response.json();

  const container = document.getElementById('controls');
  container.innerHTML = report.controls
    .map(
      (control) => `
      <article class="control-card">
        <h3>${control.control_id}</h3>
        <p>${control.description}</p>
        <p>Owner: <strong>${control.owner}</strong></p>
        <span class="status status-${control.status}">${control.status.toUpperCase()}</span>
      </article>`
    )
    .join('');
}

Promise.all([renderAudits(), renderControls()]).catch((error) => {
  console.error(error);
  document.body.insertAdjacentHTML(
    'beforeend',
    '<p>Unable to load dashboard data. Ensure backend is running on port 8000.</p>'
  );
});
