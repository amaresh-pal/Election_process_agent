// Election Assistant - Queue Status JS

async function refreshQueues() {
    try {
        const res = await fetch('/transparency/api/live-stats');
        const data = await res.json();
        console.log('Queue data refreshed:', data.queues);
        // Reload page to re-render with Jinja (simplified approach)
        window.location.reload();
    } catch (err) {
        console.error('Failed to refresh queues:', err);
        alert('Failed to refresh. Please try again.');
    }
}

// Auto-refresh every 5 minutes
setInterval(refreshQueues, 5 * 60 * 1000);
