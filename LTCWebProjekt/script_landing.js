

const texts = ["Lerne Python",
               "Lerne JavaScript",
               "Lerne Kotlin",
               "Lerne Swift",
               "Lerne HTML",
               "Lerne CSS"
];

let count = 0, index = 6, currentText = "", letter = "";

(function type() {
  if (count === texts.length) count = 0;
  currentText = texts[count];
  letter = currentText.slice(0, ++index);
  
  document.querySelector("h1").textContent = letter;
  if (letter.length === currentText.length) {
    setTimeout(() => {
      let deleteInterval = setInterval(() => {
        letter = currentText.slice(0, --index);
        document.querySelector("h1").textContent = letter;
        if (letter === "Lerne ") { clearInterval(deleteInterval); count++; index = 6; setTimeout(type, 500); }
      }, 50);
    }, 1500);
  } else { setTimeout(type, 50); }
}());