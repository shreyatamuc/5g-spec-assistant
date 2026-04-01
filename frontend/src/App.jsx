import { useState } from "react";
import axios from "axios";

export default function App() {
  const [query, setQuery] = useState("");
  const [answer, setAnswer] = useState("");
  const [citations, setCitations] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
    if (!query.trim()) return;

    setLoading(true);
    try {
      const res = await axios.post("http://127.0.0.1:8000/ask", {
        query: query,
      });

      setAnswer(res.data.answer || "");
      setCitations(res.data.citations || []);
    } catch (error) {
      console.error(error);
      setAnswer("Error calling backend");
      setCitations([]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: "900px", margin: "40px auto", fontFamily: "Arial" }}>
      <h1>5G Spec Assistant</h1>

      <textarea
        rows="5"
        style={{ width: "100%", padding: "12px" }}
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask something like: Explain RRC Reconfiguration"
      />

      <button
        onClick={handleAsk}
        style={{ marginTop: "12px", padding: "10px 16px", cursor: "pointer" }}
      >
        {loading ? "Thinking..." : "Ask"}
      </button>

      <div style={{ marginTop: "30px" }}>
        <h2>Answer</h2>
        <div style={{ whiteSpace: "pre-wrap", lineHeight : "1.6" }}>{answer}</div>
      </div>

      <div style={{ marginTop: "30px" }}>
        <h2>Citations</h2>
        {citations.map((c, idx) => (
          <div
            key={idx}
            style={{
              border: "1px solid #ccc",
              padding: "12px",
              marginBottom: "12px",
              borderRadius: "8px"
            }}
          >
            <strong>{c.source}</strong> | Section: {c.section} | Chunk: {c.chunk_id}
            <p>{c.text_preview}</p>
          </div>
        ))}
      </div>
    </div>
  );
}