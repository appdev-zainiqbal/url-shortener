'use client';

import { useState } from 'react';
import axios from 'axios';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { API_URL } from '../../api/config';

export default function Login() {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const router = useRouter();

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        try {
            const res = await axios.post(`${API_URL}/auth/login`, { email, password });
            const token = res.data.access_token;
            console.log('Token received:', token ? 'Yes (length: ' + token.length + ')' : 'No');
            if (token) {
                localStorage.setItem('token', token);
                console.log('Token stored in localStorage');
                // Wait a bit to ensure localStorage is updated
                setTimeout(() => {
                    router.push('/dashboard');
                }, 100);
            } else {
                alert('No token received from server');
            }
        } catch (err: any) {
            console.error('Login error:', err.response?.data);
            alert(err.response?.data?.detail || 'Login failed');
        }
    };

    return (
        <div className="flex items-center justify-center h-screen">
            <form onSubmit={handleSubmit} className="bg-white p-8 rounded shadow-md w-96">
                <h1 className="text-2xl font-bold mb-4 text-center">Welcome Back!</h1>
                <p className="text-gray-600 mb-6 text-center">Please enter your details</p>
                <input
                    type="email"
                    placeholder="Email"
                    value={email}
                    onChange={e => setEmail(e.target.value)}
                    className="w-full p-2 mb-4 border rounded"
                />
                <input
                    type="password"
                    placeholder="Password"
                    value={password}
                    onChange={e => setPassword(e.target.value)}
                    className="w-full p-2 mb-4 border rounded"
                />
                <button type="submit" className="w-full bg-green-500 text-white p-2 rounded">Login</button>

                <p className="text-gray-600 mt-4 text-center">Don't have an account? <Link href="/auth/register" className="text-green-500">Register</Link></p>
            </form>
        </div>
    );
}
