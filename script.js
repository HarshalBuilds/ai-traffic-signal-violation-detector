// API Base URL
const API_BASE = 'http://127.0.0.1:5000/api';

// Get DOM elements
const video = document.getElementById("camera");
const fullscreenBtn = document.getElementById("fullscreenBtn");
const violationList = document.getElementById("violationList");
const violationCount = document.getElementById("violationCount");
const systemStatus = document.getElementById("systemStatus");
const cameraStatus = document.getElementById("cameraStatus");
const aboutModal = document.getElementById("aboutModal");
const cameraOverlay = document.getElementById("cameraOverlay");

// Full screen when button is clicked
fullscreenBtn.addEventListener("click", () => {
    if (video.requestFullscreen) {
        video.requestFullscreen();
    } else if (video.webkitRequestFullscreen) {
        video.webkitRequestFullscreen();
    } else if (video.msRequestFullscreen) {
        video.msRequestFullscreen();
    }
});

// Handle video load error
video.addEventListener('error', () => {
    console.error('Video feed error detected');
    cameraStatus.textContent = 'Error';
    cameraStatus.style.color = 'red';
    if (cameraOverlay) {
        cameraOverlay.innerHTML = '<p>Camera unavailable.<br>Please connect a webcam and refresh.</p>';
        cameraOverlay.style.display = 'flex';
    }
});

// Handle video load success
video.addEventListener('load', () => {
    cameraStatus.textContent = 'Live';
    cameraStatus.style.color = 'white';
    if (cameraOverlay) {
        cameraOverlay.style.display = 'none';
    }
});

// Fetch violations from backend
async function fetchViolations() {
    try {
        const response = await fetch(`${API_BASE}/violations`);
        if (response.ok) {
            const violations = await response.json();
            return violations;
        }
    } catch (error) {
        console.error('Error fetching violations:', error);
    }
    return [];
}

// Update violation list in UI
async function updateViolationList() {
    const violations = await fetchViolations();
    
    // Update count
    violationCount.textContent = violations.length;
    
    // Clear existing list
    violationList.innerHTML = '';
    
    // Add violations (show most recent first, max 10)
    const recentViolations = violations.slice(0, 10);
    
    recentViolations.forEach(violation => {
        const row = document.createElement('tr');
        
        const timeCell = document.createElement('td');
        timeCell.textContent = formatTime(violation.timestamp);
        
        const vehicleCell = document.createElement('td');
        vehicleCell.textContent = violation.vehicle_type || 'Unknown';
        
        const imageCell = document.createElement('td');
        if (violation.image) {
            const img = document.createElement('img');
            img.src = violation.image;
            img.alt = 'Violation';
            img.style.width = '50px';
            img.style.height = '30px';
            img.style.objectFit = 'cover';
            img.style.cursor = 'pointer';
            img.onclick = () => viewViolationImage(violation.image);
            imageCell.appendChild(img);
        } else {
            imageCell.textContent = 'N/A';
        }
        
        row.appendChild(timeCell);
        row.appendChild(vehicleCell);
        row.appendChild(imageCell);
        violationList.appendChild(row);
    });
}

// Format timestamp
function formatTime(timestamp) {
    if (!timestamp) return 'N/A';
    try {
        const date = new Date(timestamp);
        return date.toLocaleTimeString();
    } catch {
        return timestamp;
    }
}

// View violation image in modal
function viewViolationImage(imageUrl) {
    const modal = document.createElement('div');
    modal.className = 'modal';
    modal.style.display = 'block';
    modal.innerHTML = `
        <div class="modal-content">
            <span class="close" onclick="this.parentElement.parentElement.remove()">&times;</span>
            <img src="${imageUrl}" style="width: 100%; max-width: 500px;">
        </div>
    `;
    document.body.appendChild(modal);
}

// Refresh violations
async function refreshViolations() {
    await updateViolationList();
    alert('Records refreshed!');
}

// Clear all violations
async function clearViolations() {
    if (confirm('Are you sure you want to clear all violation records?')) {
        try {
            const response = await fetch(`${API_BASE}/violations/clear`, {
                method: 'POST'
            });
            if (response.ok) {
                await updateViolationList();
                alert('All records cleared!');
            }
        } catch (error) {
            console.error('Error clearing violations:', error);
            alert('Error clearing records');
        }
    }
}

// Start detection (triggers the server's detection)
function startDetection() {
    alert('Detection is running! The camera feed shows real-time detection. Violations will be automatically recorded.');
}

// Show about modal
function showAbout() {
    aboutModal.style.display = 'block';
}

// Close modal
function closeModal() {
    aboutModal.style.display = 'none';
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target === aboutModal) {
        aboutModal.style.display = 'none';
    }
}

// Export data as JSON
async function exportData() {
    const violations = await fetchViolations();
    const dataStr = JSON.stringify(violations, null, 2);
    const blob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    
    const a = document.createElement('a');
    a.href = url;
    a.download = `violations_${new Date().toISOString().split('T')[0]}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// Check camera status
async function checkCameraStatus() {
    try {
        // First check via the API
        const response = await fetch(`${API_BASE}/camera-status`);
        if (response.ok) {
            const status = await response.json();
            if (status.available && status.is_opened) {
                cameraStatus.textContent = 'Live';
                cameraStatus.style.color = 'white';
                if (cameraOverlay) cameraOverlay.style.display = 'none';
                return;
            } else if (!status.available) {
                cameraStatus.textContent = 'No Camera';
                cameraStatus.style.color = 'orange';
                if (cameraOverlay) {
                    cameraOverlay.innerHTML = '<p>No camera detected.<br>Please connect a webcam to start detection.</p>';
                    cameraOverlay.style.display = 'flex';
                }
                return;
            }
        }
        
        // Fallback: try loading the image
        const img = new Image();
        img.onload = () => {
            cameraStatus.textContent = 'Live';
            cameraStatus.style.color = 'white';
            if (cameraOverlay) cameraOverlay.style.display = 'none';
        };
        img.onerror = () => {
            cameraStatus.textContent = 'Offline';
            cameraStatus.style.color = 'red';
            if (cameraOverlay) {
                cameraOverlay.innerHTML = '<p>Camera offline.<br>Please check connection and refresh.</p>';
                cameraOverlay.style.display = 'flex';
            }
        };
        img.src = `http://127.0.0.1:5000/video?t=${Date.now()}`;
    } catch (error) {
        console.error('Error checking camera status:', error);
        cameraStatus.textContent = 'Offline';
        cameraStatus.style.color = 'red';
        if (cameraOverlay) {
            cameraOverlay.innerHTML = '<p>Cannot connect to server.<br>Please ensure Flask server is running.</p>';
            cameraOverlay.style.display = 'flex';
        }
    }
}

// Initialize on page load
window.onload = function() {
    // Update violation list
    updateViolationList();
    
    // Poll for new violations every 5 seconds
    setInterval(updateViolationList, 5000);
    
    // Check camera status every 10 seconds
    setInterval(checkCameraStatus, 10000);
    
    // Initial camera check
    checkCameraStatus();
    
    console.log('AI Traffic Detection System initialized');
};
