document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById('planner-form');
    const btn = document.getElementById('plan-btn');
    const statusEl = document.getElementById('status');
    const resultEl = document.getElementById('result');
    const payBtn = document.getElementById('pay-btn');

    let latestPrice = 0;

    function setStatus(msg, danger = false) {
        statusEl.textContent = msg;
        statusEl.classList.add('show');
        if (danger) statusEl.classList.add('danger');
        else statusEl.classList.remove('danger');
    }

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const prompt = document.getElementById('prompt').value.trim();
        const email = document.getElementById('email').value.trim();
        if (!prompt) return alert('Please enter your trip request.');

        btn.disabled = true;
        setStatus('Planning your trip...', false);
        resultEl.innerHTML = '';
        payBtn.style.display = "none";

        try {
            const resp = await fetch('/api/plan', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt, email })
            });

            const data = await resp.json();
            if (!data.ok) {
                setStatus('Failed: ' + data.error, true);
                btn.disabled = false;
                return;
            }

            const { result } = data;

            // Ensure total_price is numeric
            latestPrice = parseFloat(result.total_price) || 0;
            console.log('Total price received:', result.total_price, 'Parsed as:', latestPrice);

            // Build dynamic result display
            const flightsHTML = result.flights && result.flights.length
                ? result.flights.map(f => `<pre>${JSON.stringify(f, null, 2)}</pre>`).join('')
                : "<p>No flights available</p>";

            const hotelsHTML = result.hotels && result.hotels.length
                ? result.hotels.map(h => `<pre>${JSON.stringify(h, null, 2)}</pre>`).join('')
                : "<p>No hotels available</p>";

            const activitiesHTML = result.activities && result.activities.length
                ? result.activities.map(a => `<pre>${JSON.stringify(a, null, 2)}</pre>`).join('')
                : "<p>No activities available</p>";

            const bookingsHTML = result.bookings && result.bookings.length
                ? result.bookings.map(b => `<pre>${JSON.stringify(b, null, 2)}</pre>`).join('')
                : "<p>No bookings available</p>";

            resultEl.innerHTML = `
                <div class="price-card">
                    <h3>💰 Total Trip Cost</h3>
                    <div class="price-amount">₹${latestPrice.toLocaleString('en-IN')}</div>
                    ${latestPrice > 0 ? '<button id="pay-now-inline" class="pay-button">💳 Pay Now with Razorpay</button>' : ''}
                </div>
                
                <div class="card">
                    <h3>📋 Complete Itinerary</h3>
                    <div id="itinerary-container">${result.itinerary_html || "<p>No itinerary available</p>"}</div>
                </div>
                
                <div class="grid">
                    <div class="card">
                        <h3>✈️ Flights</h3>
                        ${flightsHTML}
                    </div>
                    <div class="card">
                        <h3>🏨 Hotels</h3>
                        ${hotelsHTML}
                    </div>
                </div>
                
                <div class="card">
                    <h3>🎯 Activities</h3>
                    ${activitiesHTML}
                </div>
                
                <div class="card">
                    <h3>📝 Bookings</h3>
                    ${bookingsHTML}
                </div>
            `;

            // Add event listener for inline pay button
            const inlinePayBtn = document.getElementById('pay-now-inline');
            if (inlinePayBtn) {
                inlinePayBtn.addEventListener('click', handlePayment);
            }
            
            if (latestPrice > 0) payBtn.style.display = "block";
            setStatus('Done!' + (email ? ' Itinerary emailed.' : ''), false);

        } catch (err) {
            setStatus('Error: ' + err.message, true);
        } finally {
            btn.disabled = false;
        }
    });

    async function handlePayment() {
        if (!latestPrice || latestPrice <= 0) return alert("No valid price for payment.");

        try {
            const res = await fetch('/api/create-order', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ amount: latestPrice })
            });

            const data = await res.json();
            if (!data.ok) return alert("Payment init failed: " + data.error);

            const options = {
                key: RAZORPAY_KEY_ID,
                amount: data.order.amount,
                currency: "INR",
                name: "AI Travel Planner",
                description: "Trip Booking",
                order_id: data.order.id,
                handler: function (response) {
                    alert("✅ Payment successful! Payment ID: " + response.razorpay_payment_id);
                },
                theme: { color: "#22d3ee" }
            };

            const rzp = new Razorpay(options);
            rzp.open();
        } catch (err) {
            alert("Payment error: " + err.message);
        }
    }

    payBtn.addEventListener('click', handlePayment);
});
