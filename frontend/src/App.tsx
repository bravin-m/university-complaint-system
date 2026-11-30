import { useState } from "react";
import { calculateFee } from "./services/freeapi";

function App() {
const [balance, setBalance] = useState("");
const [result, setResult] = useState<any>(null);
const [error, setError] = useState("");
const [loading, setLoading] = useState(false);


async function handleCalculate() {
    setResult(null);
    setError("");

    if (balance.trim() === "") {
        setError("Please enter a balance.");
        return;
    }

    try {
        setLoading(true);

        const data = await calculateFee(balance);

        setResult(data);
    } catch (err) {
        setError(
            err instanceof Error
                ? err.message
                : "Something went wrong."
        );
    } finally {
        setLoading(false);
    }
}

return (
    <div>
        <h1>Fee Calculator</h1>

        <label htmlFor="balance">Enter balance:</label>

        <input
            id="balance"
            type="number"
            min="0"
            step="0.01"
            value={balance}
            onChange={(event) => setBalance(event.target.value)}
        />

        <button onClick={handleCalculate} disabled={loading}>
            {loading ? "Calculating..." : "Calculate"}
        </button>

        <h2>Response</h2>

        {error && <p>Error: {error}</p>}

        {result && (
            <div>
                <p>Original balance: {result.original_balance}</p>
                <p>Calculated balance: {result.calculated_balance}</p>
                <p>Record ID: {result.id}</p>
                <p>Created at: {result.created_at}</p>
            </div>
        )}
    </div>
);

}

export default App;
