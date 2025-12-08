// API Configuration
// Uses environment variable in production, localhost in development
export const API_URL =
    process.env.NEXT_PUBLIC_API_URL ||
    (typeof window !== 'undefined'
        ? 'http://localhost:8000'
        : 'http://localhost:8000');

