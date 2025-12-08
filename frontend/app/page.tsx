// Home page
import Link from 'next/link'

export default function Home() {
    return (
        <main className="min-h-screen flex items-center justify-center bg-gray-100">
            <div className="text-center">
                <h1 className="text-5xl font-bold text-gray-900 mb-4">URL Shortener</h1>
                <p className="text-xl text-gray-600 mb-8">Shorten your URLs quickly and easily</p>
                <div className="space-x-4">
                    <Link
                        href="/auth/login"
                        className="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-3 px-6 rounded-lg transition duration-200"
                    >
                        Login
                    </Link>
                    <Link
                        href="/auth/register"
                        className="bg-gray-600 hover:bg-gray-700 text-white font-semibold py-3 px-6 rounded-lg transition duration-200"
                    >
                        Register
                    </Link>
                    <Link
                        href="/dashboard"
                        className="bg-green-600 hover:bg-green-700 text-white font-semibold py-3 px-6 rounded-lg transition duration-200"
                    >
                        Dashboard
                    </Link>
                </div>
            </div>
        </main>
    )
}

