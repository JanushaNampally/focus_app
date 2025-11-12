// lock.js - focus timer script
let timer;
let timeLeft = 1500; // default 25 mins
let interrupted = false;

const timerDisplay = document.getElementById("timer");
const startBtn = document.getElementById("startBtn");
const resetBtn = document.getElementById("resetBtn");

function updateDisplay() {
  const minutes = Math.floor(timeLeft / 60);
  const seconds = timeLeft % 60;
  timerDisplay.textContent = 
    `${minutes.toString().padStart(2, "0")}:${seconds.toString().padStart(2, "0")}`;
}

function startTimer() {
  if (timer) return;
  timer = setInterval(() => {
    timeLeft--;
    updateDisplay();

    if (timeLeft <= 0) {
      clearInterval(timer);
      timer = null;
      alert("🎉 Great job! Focus session complete.");
    }
  }, 1000);
}

function resetTimer() {
  clearInterval(timer);
  timer = null;
  timeLeft = 1500;
  updateDisplay();
}

// Event listeners
if (startBtn) startBtn.addEventListener("click", startTimer);
if (resetBtn) resetBtn.addEventListener("click", resetTimer);

// Initialize
updateDisplay();


// pause on tab switch
document.addEventListener('visibilitychange', () => {
  if (document.hidden) {
    // user left the tab
    if (timer) {
      // pause and mark interrupted
      clearInterval(timer);
      timer = null;
      interrupted = true;
      alert("You left the page — session paused. Come back to resume your streak.");
      // optionally send an AJAX call to record interruption
      fetch('/api/session/interrupted/', { method: 'POST', credentials: 'same-origin' });
    }
  } else {
    // user returned
    if (interrupted) {
      // show option to resume
      if (confirm("Resume session?")) startTimer();
    }
  }
});
