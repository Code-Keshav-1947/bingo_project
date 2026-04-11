let music = document.getElementById("bgmusic");

document.addEventListener("click", function(){
music.play();
}, { once: true });

window.addEventListener("blur", function(){
music.pause();
});

window.addEventListener("focus", function(){
music.play();
});


let playerTurn = true;

function playerMove(cell){

if(!playerTurn) return;

if(cell.classList.contains("marked") || cell.classList.contains("computer")) return;
cell.classList.add("marked");
playerTurn = false;

setTimeout(computerMove, 800);

}


function computerMove(){

    let cells = document.querySelectorAll(".cell:not(.marked)");

    if(cells.length === 0){
    playerTurn = true;
    return;
    }

// Random move
let randomIndex = Math.floor(Math.random() * cells.length);

cells[randomIndex].classList.add("computer");

playerTurn = true;

}



