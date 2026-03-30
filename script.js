async function generateQuiz() {
    const notes = document.getElementById("notes").value;
    const quizDiv = document.getElementById("quiz");
    const loading = document.getElementById("loading");

    if (!notes) {
        alert("Please enter notes!");
        return;
    }

    loading.style.display = "block";
    quizDiv.innerHTML =  "";

    const response = await fetch("/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ notes: notes })
    });

    const data = await response.json();

    loading.style.display = "none";
    quizDiv.innerText = data.quiz;
}