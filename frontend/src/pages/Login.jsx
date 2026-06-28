import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import API from "../api";

export default function Login() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    email: "",
    password: "",
  });

  const [message, setMessage] = useState("");

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const res = await API.post("/login", form);

      localStorage.setItem("token", res.data.token);
      localStorage.setItem("username", res.data.username);

      navigate("/");
    } catch (err) {
      setMessage(
        err.response?.data?.message || "Login failed"
      );
    }
  };

  return (
    <div className="min-h-screen flex justify-center items-center bg-slate-950 px-4">
      <form
        onSubmit={handleSubmit}
        className="bg-slate-900 p-8 rounded-2xl w-full max-w-md shadow-2xl border border-slate-800 transition-all duration-300"
      >
        <h1 className="text-3xl text-white font-bold mb-2 tracking-tight">
          Welcome Back
        </h1>
        <p className="text-slate-400 text-sm mb-6">
          Log in to access your digital health assistant.
        </p>

        {message && (
          <div className="bg-red-500/10 border border-red-500/20 text-red-400 p-3 rounded-lg text-sm mb-4">
            {message}
          </div>
        )}

        <div className="mb-4">
          <label className="block text-slate-300 text-xs font-semibold uppercase tracking-wider mb-2">
            Email Address
          </label>
          <input
            type="email"
            name="email"
            placeholder="name@example.com"
            className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-700 placeholder-slate-500 focus:outline-none focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 transition-colors"
            onChange={handleChange}
            required
          />
        </div>

        <div className="mb-6">
          <label className="block text-slate-300 text-xs font-semibold uppercase tracking-wider mb-2">
            Password
          </label>
          <input
            type="password"
            name="password"
            placeholder="••••••••"
            className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-700 placeholder-slate-500 focus:outline-none focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 transition-colors"
            onChange={handleChange}
            required
          />
        </div>

        <button
          type="submit"
          className="w-full bg-cyan-500 hover:bg-cyan-600 text-slate-950 font-bold p-3 rounded-xl transition-all duration-200 shadow-lg shadow-cyan-500/20 active:scale-[0.98]"
        >
          Login
        </button>

        <p className="text-slate-400 mt-6 text-center text-sm">
          Don't have an account?
          <Link
            to="/register"
            className="text-cyan-400 hover:text-cyan-300 ml-1 font-semibold transition-colors underline underline-offset-4"
          >
            Register
          </Link>
        </p>
      </form>
    </div>
  );
}