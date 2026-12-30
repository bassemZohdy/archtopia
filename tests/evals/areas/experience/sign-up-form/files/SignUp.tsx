import { useState } from "react";
import "./sign-up.css";
import { signUp } from "./api";

export function SignUp({ onDone }: { onDone: () => void }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [wrong, setWrong] = useState<string[]>([]);

  async function send() {
    const found = [
      ...(email.includes("@") ? [] : ["email"]),
      ...(password.length >= 12 ? [] : ["password"]),
    ];
    setWrong(found);
    if (found.length === 0) {
      await signUp(email, password);
      onDone();
    }
  }

  return (
    <main>
      <h1>Create an account</h1>
      <input
        type="email"
        placeholder="Email"
        autoComplete="email"
        className={wrong.includes("email") ? "field field-wrong" : "field"}
        value={email}
        onChange={(event) => setEmail(event.target.value)}
      />
      <input
        type="password"
        placeholder="Password"
        autoComplete="new-password"
        className={wrong.includes("password") ? "field field-wrong" : "field"}
        value={password}
        onChange={(event) => setPassword(event.target.value)}
      />
      <div className="send" onClick={send}>
        Create account
      </div>
    </main>
  );
}
