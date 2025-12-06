import '../styles/globals.css';

export const metadata = {
   title: 'URL Shortener SaaS',
  description: 'FastAPI + Next.js URL Shortener',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className='bg-gray-100 min-h-screen'>{children}</body>
    </html>
  )
}
