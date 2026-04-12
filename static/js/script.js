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



