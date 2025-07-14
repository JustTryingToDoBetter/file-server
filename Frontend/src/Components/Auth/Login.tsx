import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import API from '../../api';
import { Mail, Key } from 'lucide-react';
import { motion } from 'framer-motion';

const Login: React.FC = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const payload = new URLSearchParams();
      payload.append('username', username);
      payload.append('password', password);
      const { data } = await API.post('/auth/token', payload);
      localStorage.setItem('access_token', data.access_token);
      navigate('/');
    } catch {
      setError('Invalid credentials');
    }
  };

  return (
    <motion.div
      className="flex items-center justify-center h-screen"
      initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.5 }}
    >
      <form onSubmit={handleSubmit} className="bg-white p-10 rounded-2xl shadow-xl w-96 space-y-6">
        <h2 className="text-3xl font-bold text-center text-purple-600">Welcome Back</h2>
        {error && <div className="text-red-500 text-center">{error}</div>}
        <div className="relative">
          <Mail className="absolute top-1/2 left-3 transform -translate-y-1/2 text-gray-400" />
          <input
            type="text"
            placeholder="Username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            className="w-full pl-10 p-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-400"
            required
          />
        </div>
        <div className="relative">
          <Key className="absolute top-1/2 left-3 transform -translate-y-1/2 text-gray-400" />
          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className="w-full pl-10 p-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-400"
            required
          />
        </div>
        <button
          type="submit"
          className="w-full py-3 bg-purple-600 text-white rounded-lg font-semibold hover:bg-purple-700 transition"
        >
          Log In
        </button>
      </form>
    </motion.div>
  );
};

export default Login;