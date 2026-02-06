'use client'

import { useState, useEffect } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line } from 'recharts'
import { TrendingUp, Users, DollarSign, ShoppingCart, Activity, ArrowUpRight, Sparkles, Zap } from 'lucide-react'
import MetricCard from '../components/MetricCard'
import LoadingSpinner, { LoadingCard } from '../components/LoadingSpinner'
import Footer from '../components/Footer'

interface Metrics {
  revenue: number
  orders: number
  customers: number
  period: string
  growth_rate: number
}

export default function Dashboard() {
  const [metrics, setMetrics] = useState<Metrics | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchMetrics()
  }, [])

  const fetchMetrics = async () => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8002'}/metrics/sample`)
      const data = await response.json()
      setMetrics(data)
    } catch (error) {
      console.error('Failed to fetch metrics:', error)
    } finally {
      setLoading(false)
    }
  }

  const sampleData = [
    { name: 'Week 1', revenue: 24000, orders: 240, growth: 8.2 },
    { name: 'Week 2', revenue: 28000, orders: 280, growth: 16.7 },
    { name: 'Week 3', revenue: 32000, orders: 320, growth: 14.3 },
    { name: 'Week 4', revenue: 41000, orders: 410, growth: 28.1 },
  ]

  const kpiData = [
    { name: 'Jan', value: 85000 },
    { name: 'Feb', value: 92000 },
    { name: 'Mar', value: 108000 },
    { name: 'Apr', value: 125000 },
  ]

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 flex flex-col items-center justify-center">
        <div className="mb-8">
          <Sparkles className="h-16 w-16 text-blue-600 animate-pulse" />
        </div>
        <LoadingSpinner />
        <p className="mt-4 text-xl text-gray-600 font-medium">Loading AI Business Analyst...</p>
        <p className="mt-2 text-sm text-gray-500">Initializing 4 AI agents</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
      <header className="bg-white shadow-lg border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="text-center">
            <h1 className="text-3xl sm:text-4xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
              AI Business Analyst
            </h1>
            <p className="text-gray-600 mt-2 flex items-center justify-center text-sm sm:text-base">
              <Activity className="h-4 w-4 mr-2 text-blue-500" />
              Microsoft AI Dev Days Hackathon 2026
            </p>
            <div className="mt-3 flex justify-center">
              <div className="flex items-center px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm font-medium">
                <div className="w-2 h-2 bg-green-500 rounded-full mr-2 animate-pulse"></div>
                4 Agents Active
              </div>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        {/* Metrics Cards */}
        <div style={{ display: 'flex', gap: '1.5rem', marginBottom: '2rem', flexWrap: 'wrap' }}>
          <div style={{ flex: '1 1 calc(25% - 1.5rem)', minWidth: '250px', backgroundColor: 'white', padding: '1.5rem', borderRadius: '0.75rem', boxShadow: '0 10px 15px -3px rgba(0,0,0,0.1)', border: '1px solid #f3f4f6' }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <div style={{ padding: '0.75rem', backgroundColor: '#d1fae5', borderRadius: '0.5rem' }}>
                <DollarSign style={{ height: '1.5rem', width: '1.5rem', color: '#059669' }} />
              </div>
              <span style={{ fontSize: '0.875rem', fontWeight: '500', color: '#059669' }}>+12.5%</span>
            </div>
            <h3 style={{ fontSize: '0.875rem', color: '#6b7280', marginBottom: '0.25rem' }}>Total Revenue</h3>
            <p style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#111827' }}>${metrics?.revenue?.toLocaleString() || '125,000'}</p>
          </div>

          <div style={{ flex: '1 1 calc(25% - 1.5rem)', minWidth: '250px', backgroundColor: 'white', padding: '1.5rem', borderRadius: '0.75rem', boxShadow: '0 10px 15px -3px rgba(0,0,0,0.1)', border: '1px solid #f3f4f6' }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <div style={{ padding: '0.75rem', backgroundColor: '#dbeafe', borderRadius: '0.5rem' }}>
                <ShoppingCart style={{ height: '1.5rem', width: '1.5rem', color: '#2563eb' }} />
              </div>
              <span style={{ fontSize: '0.875rem', fontWeight: '500', color: '#2563eb' }}>+8.3%</span>
            </div>
            <h3 style={{ fontSize: '0.875rem', color: '#6b7280', marginBottom: '0.25rem' }}>Total Orders</h3>
            <p style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#111827' }}>{metrics?.orders?.toLocaleString() || '1,250'}</p>
          </div>

          <div style={{ flex: '1 1 calc(25% - 1.5rem)', minWidth: '250px', backgroundColor: 'white', padding: '1.5rem', borderRadius: '0.75rem', boxShadow: '0 10px 15px -3px rgba(0,0,0,0.1)', border: '1px solid #f3f4f6' }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <div style={{ padding: '0.75rem', backgroundColor: '#f3e8ff', borderRadius: '0.5rem' }}>
                <Users style={{ height: '1.5rem', width: '1.5rem', color: '#9333ea' }} />
              </div>
              <span style={{ fontSize: '0.875rem', fontWeight: '500', color: '#9333ea' }}>+15.2%</span>
            </div>
            <h3 style={{ fontSize: '0.875rem', color: '#6b7280', marginBottom: '0.25rem' }}>Active Customers</h3>
            <p style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#111827' }}>{metrics?.customers?.toLocaleString() || '890'}</p>
          </div>

          <div style={{ flex: '1 1 calc(25% - 1.5rem)', minWidth: '250px', backgroundColor: 'white', padding: '1.5rem', borderRadius: '0.75rem', boxShadow: '0 10px 15px -3px rgba(0,0,0,0.1)', border: '1px solid #f3f4f6' }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <div style={{ padding: '0.75rem', backgroundColor: '#fed7aa', borderRadius: '0.5rem' }}>
                <TrendingUp style={{ height: '1.5rem', width: '1.5rem', color: '#ea580c' }} />
              </div>
              <span style={{ fontSize: '0.875rem', fontWeight: '500', color: '#ea580c' }}>↑ Trending</span>
            </div>
            <h3 style={{ fontSize: '0.875rem', color: '#6b7280', marginBottom: '0.25rem' }}>Growth Rate</h3>
            <p style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#111827' }}>{metrics?.growth_rate || '12.5'}%</p>
          </div>
        </div>

        {/* Enhanced Charts Section */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
          {/* Revenue Trend Chart */}
          <div className="bg-white shadow-xl rounded-2xl p-8 border border-gray-100">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-xl font-bold text-gray-900">Revenue Growth Trend</h3>
              <div className="flex items-center space-x-2">
                <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
                <span className="text-sm text-gray-600">Monthly Revenue</span>
              </div>
            </div>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={kpiData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                <XAxis dataKey="name" stroke="#6b7280" fontSize={12} />
                <YAxis stroke="#6b7280" fontSize={12} />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: '#fff', 
                    border: '1px solid #e5e7eb', 
                    borderRadius: '12px',
                    boxShadow: '0 10px 25px rgba(0,0,0,0.1)'
                  }} 
                />
                <Line 
                  type="monotone" 
                  dataKey="value" 
                  stroke="#3b82f6" 
                  strokeWidth={3}
                  dot={{ fill: '#3b82f6', strokeWidth: 2, r: 6 }}
                  activeDot={{ r: 8, stroke: '#3b82f6', strokeWidth: 2 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>

          {/* Weekly Performance */}
          <div className="bg-white shadow-xl rounded-2xl p-8 border border-gray-100">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-xl font-bold text-gray-900">Weekly Performance</h3>
              <div className="flex items-center space-x-2">
                <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                <span className="text-sm text-gray-600">Revenue</span>
              </div>
            </div>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={sampleData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                <XAxis dataKey="name" stroke="#6b7280" fontSize={12} />
                <YAxis stroke="#6b7280" fontSize={12} />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: '#fff', 
                    border: '1px solid #e5e7eb', 
                    borderRadius: '12px',
                    boxShadow: '0 10px 25px rgba(0,0,0,0.1)'
                  }} 
                />
                <Bar 
                  dataKey="revenue" 
                  fill="url(#colorGradient)" 
                  radius={[8, 8, 0, 0]}
                />
                <defs>
                  <linearGradient id="colorGradient" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#10b981" stopOpacity={0.9}/>
                    <stop offset="95%" stopColor="#059669" stopOpacity={0.7}/>
                  </linearGradient>
                </defs>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Enhanced AI Insights Panel */}
        <div className="bg-white shadow-xl rounded-2xl p-8 border border-gray-100">
          <div className="flex items-center justify-between mb-8">
            <h3 className="text-2xl font-bold text-gray-900">AI Agent Intelligence</h3>
            <div className="flex items-center space-x-2">
              <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
              <span className="text-sm text-gray-600 font-medium">Live Analysis</span>
            </div>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-xl p-6 border border-blue-200">
              <div className="flex items-center mb-4">
                <div className="p-2 bg-blue-500 rounded-lg mr-3">
                  <Activity className="h-5 w-5 text-white" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-blue-800">Analysis Agent</p>
                  <p className="text-xs text-blue-600">Data Processing</p>
                </div>
              </div>
              <p className="text-gray-800 font-medium">Revenue shows 12.5% growth with strong week-over-week momentum and seasonal optimization opportunities.</p>
            </div>
            
            <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-xl p-6 border border-green-200">
              <div className="flex items-center mb-4">
                <div className="p-2 bg-green-500 rounded-lg mr-3">
                  <TrendingUp className="h-5 w-5 text-white" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-green-800">Insight Agent</p>
                  <p className="text-xs text-green-600">Strategic Analysis</p>
                </div>
              </div>
              <p className="text-gray-800 font-medium">Customer acquisition rate is outpacing industry average by 23% - prime time for scaling operations.</p>
            </div>
            
            <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-xl p-6 border border-purple-200">
              <div className="flex items-center mb-4">
                <div className="p-2 bg-purple-500 rounded-lg mr-3">
                  <Users className="h-5 w-5 text-white" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-purple-800">Reporting Agent</p>
                  <p className="text-xs text-purple-600">Recommendations</p>
                </div>
              </div>
              <p className="text-gray-800 font-medium">Recommend increasing marketing budget by 15% to capitalize on current growth trends and market position.</p>
            </div>
          </div>
          
          {/* Quick Actions */}
          <div className="mt-8 pt-6 border-t border-gray-200">
            <h4 className="text-lg font-semibold text-gray-900 mb-4">Recommended Actions</h4>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="flex items-center p-4 bg-yellow-50 rounded-lg border border-yellow-200">
                <div className="w-2 h-2 bg-yellow-500 rounded-full mr-3"></div>
                <span className="text-sm font-medium text-gray-800">Optimize email marketing campaigns for 15% conversion boost</span>
              </div>
              <div className="flex items-center p-4 bg-blue-50 rounded-lg border border-blue-200">
                <div className="w-2 h-2 bg-blue-500 rounded-full mr-3"></div>
                <span className="text-sm font-medium text-gray-800">Implement customer retention program for premium segment</span>
              </div>
            </div>
          </div>
        </div>
      </main>
      
      <Footer />
    </div>
  )
}