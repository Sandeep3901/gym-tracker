const API_URL = 'http://localhost:5000/api';

// Fetch current status on load
async function fetchStatus() {
    try {
        const response = await fetch(`${API_URL}/status`);
        const data = await response.json();
        updateUI(data);
    } catch (error) {
        console.error("Error fetching data from API:", error);
    }
}

// Log an entry or exit
async function logAction(actionType) {
    const nameInput = document.getElementById('member-name');
    const memberName = nameInput.value;

    try {
        const response = await fetch(`${API_URL}/${actionType}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ member_name: memberName })
        });
        const data = await response.json();
        updateUI(data);
        nameInput.value = ''; // Clear input after submission
    } catch (error) {
        console.error(`Error logging ${actionType}:`, error);
    }
}

// Clear the activity logs
async function clearLogs() {
    try {
        const response = await fetch(`${API_URL}/clear_logs`, { method: 'POST' });
        const data = await response.json();
        updateUI(data);
    } catch (error) {
        console.error("Error clearing logs:", error);
    }
}

// Update the DOM based on API response
function updateUI(data) {
    // Top Card updates
    document.getElementById('current-occupancy').innerText = data.current_occupancy;
    document.getElementById('max-capacity').innerText = data.max_capacity;
    
    const badge = document.getElementById('status-badge');
    badge.innerText = data.status_level;
    
    // Update colors based on status
    let color = 'var(--accent-green)';
    let bgColor = 'var(--green-bg)';
    let msgBgColor = '#1a2e1e';
    let msgBorderColor = '#2d5a36';

    if (data.status_level === 'High') {
        color = 'var(--accent-red)';
        bgColor = 'rgba(248, 113, 113, 0.1)';
        msgBgColor = '#3a1a1a';
        msgBorderColor = '#6a2a2a';
    } else if (data.status_level === 'Medium') {
        color = '#fbbf24'; // Yellow/Orange
        bgColor = 'rgba(251, 191, 36, 0.1)';
        msgBgColor = '#3a321a';
        msgBorderColor = '#6a5a2a';
    }

    badge.style.color = color;
    badge.style.backgroundColor = bgColor;

    const progressBar = document.getElementById('progress-bar');
    progressBar.style.width = `${data.percentage}%`;
    progressBar.style.backgroundColor = color;

    const messageBox = document.getElementById('message-box');
    messageBox.innerText = data.status_message;
    messageBox.style.color = color;
    messageBox.style.backgroundColor = msgBgColor;
    messageBox.style.borderColor = msgBorderColor;

    document.getElementById('percentage-used').innerText = `${Math.round(data.percentage)}% of capacity used`;

    // Stats Row updates
    document.getElementById('total-entries').innerText = data.total_entries_today;
    document.getElementById('total-exits').innerText = data.total_exits_today;
    document.getElementById('peak-count').innerText = data.peak_count_today;

    // Logs updates
    const logList = document.getElementById('log-list');
    logList.innerHTML = ''; // Clear existing logs

    data.activity_log.forEach(log => {
        const logItem = document.createElement('div');
        logItem.className = 'log-item';
        
        const badgeClass = log.action === 'entry' ? 'entry' : 'exit';
        
        logItem.innerHTML = `
            <div>
                <div class="log-name">${log.name}</div>
                <div class="log-time">${log.time}</div>
            </div>
            <div class="log-badge ${badgeClass}">${log.action}</div>
        `;
        logList.appendChild(logItem);
    });
}

// Initialize
fetchStatus();