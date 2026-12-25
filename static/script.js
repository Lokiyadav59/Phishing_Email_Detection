
async function analyzeEmail() {
    const emailText = document.getElementById("emailText").value.trim();
    const resultBox = document.getElementById("result");
    const prediction = document.getElementById("prediction");
    const message = document.getElementById("message");
    const button = document.getElementById("analyzeBtn");

    if (emailText === "") {
        resultBox.className = "result error";
        prediction.textContent = "Input Required";
        message.textContent = "Please enter email content.";
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email: emailText })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed");
        }

        resultBox.className =
            data.prediction === "Phishing"
                ? "result phishing"
                : "result safe";

        prediction.textContent = data.prediction === "Phishing"
            ? "PHISHING EMAIL DETECTED"
            : "EMAIL APPEARS SAFE";

        message.textContent = data.message;

    } catch (error) {
        resultBox.className = "result error";
        prediction.textContent = "Error";
        message.textContent = error.message;

    } finally {
        button.disabled = false;
        button.textContent = "Analyze Email";
    }
}
