import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'AI Business Analyst Agent System',
  description: 'Multi-agent system for business intelligence and insights - Microsoft AI Dev Days Hackathon',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}