'use client';

import Link from 'next/link';
import { useAuth } from '../context/AuthContext';
import { CheckCircle, Shield, Zap, LayoutDashboard, LogOut } from 'lucide-react';

export default function Home() {
  const { state, logout } = useAuth();

  const handleLogout = async () => {
    try {
      await logout();
    } catch (error) {
      console.error('Logout error:', error);
      localStorage.removeItem('access_token');
      localStorage.removeItem('jwt_token');
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-white to-purple-100">
      {/* Header */}
      <header className="max-w-6xl mx-auto px-6 py-6 flex justify-between items-center">
        <h1 className="text-2xl font-bold">🔐 Secure Todo App</h1>
        <nav>
          {state.isAuthenticated && state.user ? (
            <div className="flex items-center gap-4">
              <span className="text-gray-700">Welcome, {state.user.email}</span>
              <button
                onClick={handleLogout}
                className="flex items-center gap-2 bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded-xl"
              >
                <LogOut size={18} /> Logout
              </button>
            </div>
          ) : (
            <div className="flex gap-3">
              <Link href="/login" className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-xl">
                Login
              </Link>
              <Link href="/signup" className="bg-white border border-indigo-600 text-indigo-600 hover:bg-indigo-50 px-4 py-2 rounded-xl">
                Sign Up
              </Link>
            </div>
          )}
        </nav>
      </header>

      {/* Hero Section */}
      <section className="max-w-6xl mx-auto px-6 py-20 text-center">
        <h2 className="text-5xl font-extrabold mb-6">
          Organize Your Tasks <span className="text-indigo-600">Effortlessly</span>
        </h2>
        <p className="text-lg text-gray-600 max-w-2xl mx-auto mb-10">
          A secure, modern Todo App powered by JWT authentication, FastAPI backend, and a clean dashboard experience.
        </p>

        {state.isAuthenticated ? (
          <Link
            href="/todos"
            className="inline-flex items-center gap-3 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-4 px-8 rounded-2xl text-lg shadow-lg"
          >
            <LayoutDashboard /> Go to Dashboard
          </Link>
        ) : (
          <p className="text-gray-500">Please login to access your dashboard</p>
        )}
      </section>

      {/* Features */}
      <section className="max-w-6xl mx-auto px-6 pb-20 grid md:grid-cols-3 gap-8">
        <div className="bg-white rounded-2xl p-6 shadow-md text-center">
          <CheckCircle className="mx-auto text-green-500 mb-4" size={40} />
          <h3 className="text-xl font-semibold mb-2">Smart Task Management</h3>
          <p className="text-gray-600">Create, complete, and manage your daily tasks easily.</p>
        </div>
        <div className="bg-white rounded-2xl p-6 shadow-md text-center">
          <Shield className="mx-auto text-blue-500 mb-4" size={40} />
          <h3 className="text-xl font-semibold mb-2">Secure Authentication</h3>
          <p className="text-gray-600">JWT-based auth to keep your data protected.</p>
        </div>
        <div className="bg-white rounded-2xl p-6 shadow-md text-center">
          <Zap className="mx-auto text-purple-500 mb-4" size={40} />
          <h3 className="text-xl font-semibold mb-2">Fast & Responsive</h3>
          <p className="text-gray-600">Smooth experience across all devices.</p>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t bg-white py-6 text-center text-gray-500">
        © {new Date().getFullYear()} Secure Todo App. All rights reserved.
      </footer>
    </div>
  );
}
