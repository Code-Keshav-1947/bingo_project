let selected = [];
let drawInterval;
const music = document.getElementById("bgmusic");

document.addEventListener("click", () => {
    music.play().catch(()=>{});
}, { once: true });

function markNumber(element, number) {
    if (selected.includes(number)) return; // Prevent double cuts
    element.classList.add("marked");
    selected.push(number);
    checkBingo();
}

function startAutoCaller() {
    document.getElementById("start-btn").style.display = "none";
    drawNext();
    drawInterval = setInterval(drawNext, 5000);
}

function drawNext() {
    fetch('/draw_number', { method: 'POST' })
        .then(res => res.json())
        .then(data => {
            if (data.over) {
                clearInterval(drawInterval);
            } else {
                let num = data.new_number;
                document.getElementById("current-number").innerText = num;
                autoCutPlayerGrid(num); // Opponent's draw cuts player's grid
            }
        });
}

function autoCutPlayerGrid(num) {
    const cells = document.querySelectorAll('.cell');
    cells.forEach(cell => {
        if (parseInt(cell.getAttribute('data-num')) === num) {
            markNumber(cell, num); // Automatically mark if player has the number
        }
    });
}

function checkBingo() {
    fetch('/check', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({selected: selected})
    })
    .then(res => res.json())
    .then(data => {
        const letters = ['B', 'I', 'N', 'G', 'O'];
        letters.forEach((l, i) => {
            document.getElementById(`letter-${l}`).style.color = (data.user_bingo > i) ? "gold" : "#334155";
        });
        if (data.user_bingo >= 5) {
            clearInterval(drawInterval);
            alert("BINGO! YOU WIN!");
            window.location.href = "/";
        }
    });
}
