import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import API from "../api";

export default function Register() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    name: "",
    age: "",
    gender: "",
    phone: "",
    username: "",
    password: "",
  });

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleRegister = async () => {
    if (!form.name || !form.username || !form.password) {
      alert("Please fill in all required fields");
      return;
    }
    try {
      const res = await API.post("/register", form);
      alert(res.data.message);
      navigate("/");
    } catch (error) {
      alert(error.response?.data?.detail || "Register failed");
    }
  };

  return (
    <div className="h-screen flex flex-col justify-center items-center bg-gray-100">
      <h1 className="text-3xl font-bold mb-6">Register</h1>

      <div className="flex flex-col gap-3 w-80">
        <input
          name="name"
          placeholder="Name *"
          onChange={handleChange}
          className="p-2 border rounded"
        />
        <input
          name="age"
          type="number"
          placeholder="Age"
          onChange={handleChange}
          className="p-2 border rounded"
        />
        <input
          name="gender"
          placeholder="Gender"
          onChange={handleChange}
          className="p-2 border rounded"
        />
        <input
          name="phone"
          placeholder="Phone"
          onChange={handleChange}
          className="p-2 border rounded"
        />
        <input
          name="username"
          placeholder="Username *"
          onChange={handleChange}
          className="p-2 border rounded"
        />
        <input
          name="password"
          type="password"
          placeholder="Password *"
          onChange={handleChange}
          className="p-2 border rounded"
        />

        <button
          onClick={handleRegister}
          className="bg-blue-600 text-white p-2 rounded hover:bg-blue-700"
        >
          Register
        </button>

        <p className="text-center text-sm">
          Already have an account?{" "}
          <Link to="/" className="text-blue-600 hover:underline">
            Login here
          </Link>
        </p>
      </div>
    </div>
  );
}