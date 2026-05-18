const API = "http://127.0.0.1:5000";

const wordDisplay = document.getElementById("wordDisplay");
const attemptsDisplay = document.getElementById("attempts");
const message = document.getElementById("message");
const stage = document.getElementById("hangman-stage");

const faces = [
  "😃",
  "😐",
  "😟",
  "😢",
  "😭",
  "💀",
  "☠️"
];

async function startGame() {

  const response = await fetch(`${API}/start`);
  const data = await response.json();

  wordDisplay.innerText = data.hidden_word;
attemptsDisplay.innerText = data.attempts;
message.innerText = data.message;

document.getElementById("hint").innerText = data.hint;
document.getElementById("category").innerText = data.category;

  stage.innerText = faces[0];
}

async function guessLetter() {

  const input = document.getElementById("letterInput");

  const letter = input.value;

  if (!letter) return;

  const response = await fetch(`${API}/guess`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ letter })
  });

  const data = await response.json();

  wordDisplay.innerText = data.hidden_word || "";
  attemptsDisplay.innerText = data.attempts || 0;

  input.value = "";

  if (data.attempts !== undefined) {
    let index = 6 - data.attempts;

    if (index >= faces.length) {
      index = faces.length - 1;
    }

    stage.innerText = faces[index];
  }

  if (data.message) {
    message.innerText = data.message;
  }

  if (data.game_over) {
    message.innerText = `💀 Game Over! Word was: ${data.word}`;
  }

  if (data.win) {
    message.innerText = "🏆 Congratulations! You Won!";
    stage.innerText = "🥳";
  }
}

startGame();