import { useMutation } from "@tanstack/react-query";
import { ArrowRight, UserPlus } from "lucide-react";
import { useState } from "react";
import { login, signup } from "../api/client.js";

export function AuthPage({ onLogin }) {
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState({
    email: "demo@example.com",
    full_name: "Demo User",
    password: "StrongPass123",
  });
  const [message, setMessage] = useState("");

  const mutation = useMutation({
    mutationFn: async () => {
      if (mode === "signup") {
        await signup(form);
      }
      return login({ email: form.email, password: form.password });
    },
    onSuccess: (data) => onLogin(data.access_token),
    onError: (error) => setMessage(error.response?.data?.detail || "Authentication failed"),
  });

  const update = (event) => setForm({ ...form, [event.target.name]: event.target.value });

  return (
    <main className="grid min-h-screen place-items-center bg-mist px-4">
      <section className="w-full max-w-md rounded-lg bg-white p-8 shadow-soft">
        <div className="mb-8">
          <p className="text-sm font-semibold uppercase tracking-wide text-brand">Career pipeline</p>
          <h1 className="mt-2 text-3xl font-bold text-ink">Track every application clearly.</h1>
          <p className="mt-3 text-slate-600">
            Sign in to manage companies, interviews, offers, rejections, and follow-up dates.
          </p>
        </div>

        <div className="mb-6 grid grid-cols-2 rounded-lg bg-slate-100 p-1">
          {["login", "signup"].map((item) => (
            <button
              key={item}
              className={`rounded-md py-2 text-sm font-semibold ${
                mode === item ? "bg-white text-brand shadow-sm" : "text-slate-500"
              }`}
              onClick={() => setMode(item)}
            >
              {item === "login" ? "Login" : "Sign up"}
            </button>
          ))}
        </div>

        <form
          className="space-y-4"
          onSubmit={(event) => {
            event.preventDefault();
            setMessage("");
            mutation.mutate();
          }}
        >
          {mode === "signup" && (
            <label className="field">
              <span>Full name</span>
              <input name="full_name" value={form.full_name} onChange={update} />
            </label>
          )}
          <label className="field">
            <span>Email</span>
            <input name="email" type="email" value={form.email} onChange={update} />
          </label>
          <label className="field">
            <span>Password</span>
            <input name="password" type="password" value={form.password} onChange={update} />
          </label>
          {message && <p className="rounded-md bg-red-50 px-3 py-2 text-sm text-red-700">{message}</p>}
          <button className="primary-button w-full" disabled={mutation.isPending}>
            {mode === "signup" ? <UserPlus size={18} /> : <ArrowRight size={18} />}
            {mutation.isPending ? "Working..." : mode === "signup" ? "Create account" : "Login"}
          </button>
        </form>
      </section>
    </main>
  );
}

