import type { Metadata } from 'next'
import './globals.css'

// Default tab title/description for every page in the app.
export const metadata: Metadata = {
  title: 'Research Opportunity Tracker',
  description: 'Track research opportunities for international CS students in the USA',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className="bg-gray-50 text-gray-900">{children}</body>
    </html>
  )
}
