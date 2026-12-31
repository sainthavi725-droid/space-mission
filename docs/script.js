const state = { all: [], filtered: [], sortKey: "mission_id", sortDirection: 1 };
const chartInstances = {};

function uniqueSorted(key) {
  return [...new Set(state.all.map(row => row[key]).filter(value => value !== null && value !== ""))]
    .sort((a, b) => String(a).localeCompare(String(b), undefined, { numeric: true }));
}

function populateSelect(id, key) {
  const select = document.getElementById(id);
  uniqueSorted(key).forEach(value => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = value;
    select.appendChild(option);
  });
}

function average(rows, key) {
  if (!rows.length) return 0;
  return rows.reduce((sum, row) => sum + (Number(row[key]) || 0), 0) / rows.length;
}

function sum(rows, key) {
  return rows.reduce((total, row) => total + (Number(row[key]) || 0), 0);
}

function counts(rows, key) {
  return rows.reduce((result, row) => {
    const value = row[key] ?? "Unknown";
    result[value] = (result[value] || 0) + 1;
    return result;
  }, {});
}

function chartDefaults() {
  Chart.defaults.color = "#99a9c4";
  Chart.defaults.borderColor = "#263450";
}

function renderChart(id, type, data, options = {}) {
  if (chartInstances[id]) chartInstances[id].destroy();
  chartInstances[id] = new Chart(document.getElementById(id), {
    type,
    data,
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { labels: { color: "#99a9c4" } } },
      ...options,
    },
  });
}

function applyFilters() {
  const missionType = document.getElementById("missionType").value;
  const targetType = document.getElementById("targetType").value;
  const launchVehicle = document.getElementById("launchVehicle").value;
  const launchYear = document.getElementById("launchYear").value;

  state.filtered = state.all.filter(row =>
    (!missionType || row.mission_type === missionType) &&
    (!targetType || row.target_type === targetType) &&
    (!launchVehicle || row.launch_vehicle === launchVehicle) &&
    (!launchYear || String(row.launch_year) === launchYear)
  );
  updateDashboard();
}

function updateDashboard() {
  const rows = state.filtered;
  document.getElementById("kpiMissions").textContent = rows.length.toLocaleString();
  document.getElementById("kpiCost").textContent = `$${sum(rows, "mission_cost_billion_usd").toFixed(1)}B`;
  document.getElementById("kpiSuccess").textContent = `${average(rows, "mission_success_pct").toFixed(1)}%`;
  document.getElementById("kpiYield").textContent = average(rows, "scientific_yield_points").toFixed(1);
  document.getElementById("kpiCrew").textContent = sum(rows, "crew_size").toLocaleString();

  const missionCounts = counts(rows, "mission_type");
  renderChart("missionTypeChart", "bar", {
    labels: Object.keys(missionCounts),
    datasets: [{ label: "Missions", data: Object.values(missionCounts), backgroundColor: "#62d9ff" }],
  }, { scales: { x: { ticks: { color: "#99a9c4" } }, y: { beginAtZero: true } } });

  renderChart("costYieldChart", "scatter", {
    datasets: [{
      label: "Missions",
      data: rows.map(row => ({ x: Number(row.mission_cost_billion_usd), y: Number(row.scientific_yield_points) })),
      backgroundColor: "#a78bfa",
    }],
  }, { scales: { x: { title: { display: true, text: "Cost (billion USD)" } }, y: { title: { display: true, text: "Scientific Yield" } } } });

  const vehicleSuccess = {};
  uniqueSorted("launch_vehicle").forEach(vehicle => {
    const vehicleRows = rows.filter(row => row.launch_vehicle === vehicle);
    vehicleSuccess[vehicle] = average(vehicleRows, "mission_success_pct");
  });
  renderChart("vehicleSuccessChart", "bar", {
    labels: Object.keys(vehicleSuccess),
    datasets: [{ label: "Average Success %", data: Object.values(vehicleSuccess), backgroundColor: "#7dd3fc" }],
  }, { scales: { y: { beginAtZero: true, max: 100 } } });

  const monthly = counts(rows, "launch_month");
  const monthLabels = Array.from({ length: 12 }, (_, index) => String(index + 1));
  renderChart("monthlyChart", "line", {
    labels: monthLabels,
    datasets: [{
      label: "Launches",
      data: monthLabels.map(month => monthly[month] || 0),
      borderColor: "#62d9ff",
      backgroundColor: "rgba(98,217,255,.18)",
      fill: true,
      tension: 0.35,
    }],
  }, { scales: { y: { beginAtZero: true } } });

  renderChart("fuelDistanceChart", "scatter", {
    datasets: [{
      label: "Missions",
      data: rows.map(row => ({ x: Number(row.distance_from_earth_ly), y: Number(row.fuel_consumption_tons) })),
      backgroundColor: "#22d3a7",
    }],
  }, { scales: { x: { title: { display: true, text: "Distance (light-years)" } }, y: { title: { display: true, text: "Fuel (tons)" } } } });

  renderTable();
  document.getElementById("status").textContent = `${rows.length} of ${state.all.length} missions shown`;
}

function renderTable() {
  const search = document.getElementById("search").value.trim().toLowerCase();
  let rows = state.filtered.filter(row =>
    Object.values(row).some(value => String(value).toLowerCase().includes(search))
  );
  rows = [...rows].sort((a, b) => {
    const left = a[state.sortKey];
    const right = b[state.sortKey];
    const comparison = typeof left === "number" && typeof right === "number"
      ? left - right
      : String(left).localeCompare(String(right), undefined, { numeric: true });
    return comparison * state.sortDirection;
  });

  document.getElementById("missionTable").innerHTML = rows.slice(0, 300).map(row => `
    <tr>
      <td>${row.mission_id}</td>
      <td>${row.launch_date}</td>
      <td>${row.mission_type}</td>
      <td>${row.target_name}</td>
      <td>${row.launch_vehicle}</td>
      <td>${Number(row.mission_cost_billion_usd).toFixed(2)}</td>
      <td>${Number(row.mission_success_pct).toFixed(2)}</td>
    </tr>
  `).join("");
}

async function initialize() {
  try {
    const response = await fetch("../data/processed/missions_clean.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    state.all = await response.json();
    state.filtered = [...state.all];
    populateSelect("missionType", "mission_type");
    populateSelect("targetType", "target_type");
    populateSelect("launchVehicle", "launch_vehicle");
    populateSelect("launchYear", "launch_year");
    chartDefaults();
    updateDashboard();

    ["missionType", "targetType", "launchVehicle", "launchYear"].forEach(id =>
      document.getElementById(id).addEventListener("change", applyFilters)
    );
    document.getElementById("search").addEventListener("input", renderTable);
    document.querySelectorAll("th[data-sort]").forEach(header => {
      header.addEventListener("click", () => {
        const key = header.dataset.sort;
        state.sortDirection = state.sortKey === key ? state.sortDirection * -1 : 1;
        state.sortKey = key;
        renderTable();
      });
    });
    document.getElementById("resetFilters").addEventListener("click", () => {
      ["missionType", "targetType", "launchVehicle", "launchYear"].forEach(id =>
        document.getElementById(id).value = ""
      );
      applyFilters();
    });
  } catch (error) {
    document.getElementById("status").textContent = `Unable to load mission data: ${error.message}`;
  }
}

initialize();
