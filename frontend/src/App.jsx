import { useEffect, useState } from "react";

export default function App() {
  const [issues, setIssues] = useState([]);
  const [title, setTitle] = useState("");

  useEffect(() => {
    fetch("http://localhost:8000/issues")
      .then((res) => res.json())
      .then((data) => setIssues(data))
      .catch(() => setIssues([]));
  }, []);

  const addIssue = async (e) => {
    e.preventDefault();
    if (!title.trim()) return;
    const res = await fetch("http://localhost:8000/issues", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title }),
    });
    const created = await res.json();
    setIssues([...issues, created]);
    setTitle("");
  };

  return (
    <main style={{ padding: "2rem", fontFamily: "sans-serif" }}>
      <h1>Task and Issue Tracker</h1>
      <form onSubmit={addIssue}>
        <input
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="New issue title"
        />
        <button type="submit">Add Issue</button>
      </form>
      <ul>
        {issues.map((issue) => (
          <li key={issue.id}>
            <strong>{issue.title}</strong> ({issue.status})
          </li>
        ))}
      </ul>
    </main>
  );
}