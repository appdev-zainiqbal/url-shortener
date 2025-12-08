'use client';
import QRCodeModal from '../components/QRCodeModal';
import { API_URL } from '../api/config';

import { useEffect, useState } from 'react';
import axios from 'axios';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';


interface URL {
    id: number;
    short_code: string;
    original_url: string;
    clicks: number;
}

export default function Dashboard() {
    const [urls, setUrls] = useState<URL[]>([]);
    const [newUrl, setNewUrl] = useState('');
    const [copiedCode, setCopiedCode] = useState<string | null>(null);
    const [qrCodeOpen, setQrCodeOpen] = useState<string | null>(null);
    const [loading, setLoading] = useState(false);
    const [lastRefresh, setLastRefresh] = useState<Date | null>(null);
    const [mounted, setMounted] = useState(false);

    // Set mounted state to prevent hydration mismatch
    useEffect(() => {
        setMounted(true);
        setLastRefresh(new Date());
    }, []);

    // Fetch URLs on mount
    useEffect(() => {
        fetchUrls();
    }, []);

    // Auto-refresh when window regains focus (user returns to tab)
    useEffect(() => {
        const handleFocus = () => {
            fetchUrls();
        };

        window.addEventListener('focus', handleFocus);
        return () => window.removeEventListener('focus', handleFocus);
    }, []);

    // Auto-refresh every 10 seconds
    useEffect(() => {
        const interval = setInterval(() => {
            fetchUrls();
        }, 100000); // Refresh every 10 seconds

        return () => clearInterval(interval);
    }, []);

    const getToken = () => {
        if (typeof window !== 'undefined') {
            return localStorage.getItem('token') || '';
        }
        return '';
    };

    const CopyToClipboard = async (shortCode: string) => {
        const fullUrl = `${window.location.origin}/urls/${shortCode}`;
        try {
            await navigator.clipboard.writeText(fullUrl);
            setCopiedCode(shortCode);
            // Reset after 2 seconds
            setTimeout(() => setCopiedCode(null), 2000);
        } catch (err) {
            alert('Failed to copy to clipboard');
        }
    }

    const fetchUrls = async (showLoading = false) => {
        const token = getToken();
        if (!token) {
            console.error('No token found in localStorage');
            return;
        }

        if (showLoading) {
            setLoading(true);
        }

        try {
            const res = await axios.get(`${API_URL}/urls`, {
                headers: {
                    'Authorization': `Bearer ${token}`,
                    'Content-Type': 'application/json'
                }
            });
            setUrls(res.data);
            setLastRefresh(new Date());
        } catch (err: any) {
            console.error('Error fetching URLs:', {
                status: err.response?.status,
                data: err.response?.data,
            });
            if (err.response?.status === 401) {
                alert('Authentication failed. Please login again.');
                if (typeof window !== 'undefined') {
                    localStorage.removeItem('token');
                    window.location.href = '/auth/login';
                }
            } else {
                // Don't show alert on auto-refresh errors to avoid spam
                if (showLoading) {
                    alert('Error fetching URLs: ' + (err.response?.data?.detail || err.message));
                }
            }
        } finally {
            if (showLoading) {
                setLoading(false);
            }
        }
    };

    const handleRefresh = () => {
        fetchUrls(true);
    };

    const createUrl = async () => {
        const token = getToken();
        if (!token) {
            alert('Please login first');
            return;
        }
        try {
            await axios.post(`${API_URL}/urls/`,
                { original_url: newUrl },
                {
                    headers: {
                        'Authorization': `Bearer ${token}`,
                        'Content-Type': 'application/json'
                    }
                }
            );
            setNewUrl('');
            fetchUrls();
        } catch (err: any) {
            console.error('Error creating URL:', err.response?.data);
            if (err.response?.status === 401) {
                alert('Session expired. Please login again.');
                if (typeof window !== 'undefined') {
                    localStorage.removeItem('token');
                    window.location.href = '/auth/login';
                }
            } else {
                alert(err.response?.data?.detail || 'Error creating URL');
            }
        }
    };

    const getAnalytics = () => {
        if (urls.length === 0) {
            return {
                totalUrls: 0,
                totalClicks: 0,
                averageClicks: 0,
                mostClicked: null,
                leastClicked: null
            };
        }

        const totalClicks = urls.reduce((sum, url) => sum + url.clicks, 0);
        const averageClicks = Math.round(totalClicks / urls.length);

        const mostClicked = urls.reduce((max, url) =>
            url.clicks > max.clicks ? url : max, urls[0]
        );

        const leastClicked = urls.reduce((min, url) =>
            url.clicks < min.clicks ? url : min, urls[0]
        );

        return {
            totalUrls: urls.length,
            totalClicks,
            averageClicks,
            mostClicked: mostClicked.clicks > 0 ? mostClicked : null,
            leastClicked: leastClicked.clicks > 0 ? leastClicked : null
        };
    };

    const analytics = getAnalytics();

    return (
        <div className="p-8">
            <div className="flex justify-between items-center mb-6">
                <h1 className="text-3xl font-bold">Dashboard</h1>
                <div className="flex items-center gap-4">
                    {mounted && lastRefresh && (
                        <span className="text-sm text-gray-500">
                            Last updated: {lastRefresh.toLocaleTimeString()}
                        </span>
                    )}
                    <button
                        onClick={handleRefresh}
                        disabled={loading}
                        className={`px-4 py-2 rounded text-sm ${loading
                            ? 'bg-gray-400 cursor-not-allowed'
                            : 'bg-blue-500 hover:bg-blue-600 text-white'
                            }`}
                    >
                        {loading ? '⟳ Refreshing...' : '⟳ Refresh'}
                    </button>
                </div>
            </div>


            <div className='grid grid-cols-1 md:grid-cols-4 gap-4 mb-6'>
                <div className='bg-white p-4 rounded-lg shadow'>
                    <h3 className='text-gray-600 font-medium'>Total Urls</h3>
                    <p className="text-2xl font-bold text-blue-600">{analytics.totalUrls}</p>
                </div>
                <div className='bg-white p-4 rounded-lg shadow'>
                    <h3 className='text-gray-600 font-medium'>Total Clicks</h3>
                    <p className="text-2xl font-bold text-blue-600">{analytics.totalClicks}</p>
                </div>
                <div className='bg-white p-4 rounded-lg shadow'>
                    <h3 className='text-gray-600 font-medium'>Average Clicks</h3>
                    <p className="text-2xl font-bold text-purple-600">{analytics.averageClicks}</p>
                </div>
                <div className='bg-white p-4 rounded-lg shadow'>
                    <h3 className='text-gray-600 font-medium'>Most Clicked URL</h3>
                    <p className="text-sm font-bold text-orange-600">
                        {analytics.mostClicked
                            ? `${analytics.mostClicked.short_code} (${analytics.mostClicked.clicks})`
                            : 'N/A'}
                    </p>
                </div>

            </div>



            <div className="mb-6 flex gap-2">
                <input
                    type="text"
                    placeholder="Enter URL"
                    value={newUrl}
                    onChange={e => setNewUrl(e.target.value)}
                    className="border p-2 rounded flex-1"
                />
                <button onClick={createUrl} className="bg-blue-500 text-white px-4 rounded">Shorten</button>
            </div>

            <table className="w-full table-auto border">
                <thead>
                    <tr className="bg-gray-200">
                        <th className="border px-4 py-2">Short Code</th>
                        <th className="border px-4 py-2">Original URL</th>
                        <th className="border px-4 py-2">Clicks</th>
                        <th className="border px-4 py-2">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {urls.map(url => (
                        <tr key={url.id}>
                            <td className="border px-4 py-2">{url.short_code}</td>
                            <td className="border px-4 py-2">{url.original_url}</td>
                            <td className="border px-4 py-2">{url.clicks}</td>
                            <td className="border px-4 py-2">
                                <div className="flex gap-2 items-center">
                                    <button
                                        onClick={() => CopyToClipboard(url.short_code)}
                                        className={`px-3 py-1 rounded text-sm transition-all ${copiedCode === url.short_code
                                            ? 'bg-green-500 text-white'
                                            : 'bg-blue-500 text-white hover:bg-blue-600'
                                            }`}
                                    >
                                        {copiedCode === url.short_code ? (
                                            <span className="flex items-center gap-1">
                                                ✓ Copied!
                                            </span>
                                        ) : (
                                            <span className="flex items-center gap-1">
                                                📋 Copy
                                            </span>
                                        )}
                                    </button>
                                    <button
                                        onClick={() => setQrCodeOpen(url.short_code)}
                                        className="px-3 py-1 bg-green-500 text-white rounded text-sm hover:bg-green-600 transition-colors"
                                    >
                                        📱 QR Code
                                    </button>
                                    <a
                                        href={`${API_URL}/urls/${url.short_code}`}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        onClick={() => {
                                            // Refresh after a short delay to capture the click
                                            setTimeout(() => {
                                                fetchUrls();
                                            }, 2000); // Wait 2 seconds for click to be tracked
                                        }}
                                        className="px-3 py-1 bg-gray-500 text-white rounded text-sm hover:bg-gray-600 transition-colors text-center"
                                    >
                                        🔗 Open
                                    </a>
                                </div>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>

            <div className='bg-white p-4 rounded-lg shadow mt-6'>
                <h3 className='text-lg font-bold mb-4'>Clicks by URL</h3>
                <ResponsiveContainer width="100%" height={300}>
                    <BarChart data={urls}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey="short_code" />
                        <YAxis />
                        <Tooltip />
                        <Bar dataKey="clicks" fill="#8884d8" />
                    </BarChart>
                </ResponsiveContainer>
            </div>

            <QRCodeModal
                shortCode={qrCodeOpen}
                isOpen={qrCodeOpen !== null}
                onClose={() => setQrCodeOpen(null)}
            />
        </div>
    );
}

