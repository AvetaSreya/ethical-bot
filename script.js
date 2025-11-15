async function checkBreach() {
    const email = document.getElementById("emailInput").value;
    const resultBox = document.getElementById("result");

    if (!email.trim()) {
        alert("Please enter an email");
        return;
    }

    resultBox.innerHTML = `<div class="loading">Checking...</div>`;

    try {
        const res = await fetch(`http://127.0.0.1:8000/check/${email}`);
        const data = await res.json();

        // No breaches found
        if (!data.breaches || data.breaches.length === 0) {
            resultBox.innerHTML = `
                <div style="color: lightgreen;">
                    <h2>No Breaches Found 🎉</h2>
                    <p>Your email appears safe.</p>
                </div>
            `;
            return;
        }

        // Build breach card HTML
        let html = `<h2>⚠ Breaches Found</h2>`;
        
        data.breaches.forEach(b => {
            html += `
                <div class="breach-card ${b.risk.toLowerCase()}">
                    <h3>${b.source}</h3>
                    <p><strong>Password:</strong> ${b.password}</p>
                    <p><strong>Breach Date:</strong> ${b.breach_date}</p>
                    <p><strong>Risk Level:</strong> ${b.risk}</p>
                </div>
            `;
        });

        resultBox.innerHTML = html;

        showPopupAlert(data.breaches.length);

    } catch (error) {
        resultBox.innerHTML = `<p style='color:red;'>Error connecting to server.</p>`;
    }
}

function showPopupAlert(count) {
    const popup = document.getElementById("popup-alert");
    popup.innerHTML = `⚠ ${count} breach(es) found!`;
    popup.style.display = "block";

    setTimeout(() => {
        popup.style.display = "none";
    }, 3000);
}
