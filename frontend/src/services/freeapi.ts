const API_URL = "http://127.0.0.1:8000/api/fees";

export async function calculateFee(balance: string) {
const response = await fetch(`${API_URL}/calculate/`, {
method: "POST",
headers: {
"Content-Type": "application/json",
},
body: JSON.stringify({
balance: balance,
}),
});

if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
}

return await response.json();


}
