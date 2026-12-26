'use client'

/** Main page: stats chips, filters, paginated opportunity grid, refresh button. */

import { useEffect, useState } from 'react'
import {
  fetchOpportunities,
  fetchStats,
  runScrapers,
  Opportunity,
  OpportunityFilters,
  OpportunityStats,
} from '@/lib/api'
import Filters from '@/components/Filters'
import OpportunityCard from '@/components/OpportunityCard'

/** Number of opportunities fetched per page / per "Load more" click. */
const PAGE_SIZE = 50

export default function Home() {
  const [opportunities, setOpportunities] = useState<Opportunity[]>([])
  const [stats, setStats] = useState<OpportunityStats | null>(null)
  const [loading, setLoading] = useState(true)
  const [loadingMore, setLoadingMore] = useState(false)
  const [scraping, setScraping] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [filters, setFilters] = useState<OpportunityFilters>({})
  const [limit, setLimit] = useState(PAGE_SIZE)

  useEffect(() => {
    setLoading(true)
    setError(null)
    setLimit(PAGE_SIZE)
    Promise.all([
      fetchOpportunities({ ...filters, limit: PAGE_SIZE }),
      fetchStats(),
    ])
      .then(([opps, s]) => {
        setOpportunities(opps)
        setStats(s)
      })
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false))
  }, [filters])

  const loadMore = () => {
    const newLimit = limit + PAGE_SIZE
    setLoadingMore(true)
    fetchOpportunities({ ...filters, limit: newLimit })
      .then((opps) => {
        setOpportunities(opps)
        setLimit(newLimit)
      })
      .catch((err) => setError(err.message))
      .finally(() => setLoadingMore(false))
  }

  const refresh = async () => {
    setScraping(true)
    setError(null)
    try {
      await runScrapers()
      const [opps, s] = await Promise.all([
        fetchOpportunities({ ...filters, limit }),
        fetchStats(),
      ])
      setOpportunities(opps)
      setStats(s)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Refresh failed')
    } finally {
      setScraping(false)
    }
  }

  return (
    <main className="max-w-6xl mx-auto p-4">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h1 className="text-3xl font-bold">Research Opportunities</h1>
          <p className="text-gray-600">
            Real-time research opportunities for international CS students in the USA.
          </p>
        </div>
        <button
          onClick={refresh}
          disabled={scraping}
          className="bg-gray-800 text-white px-4 py-2 rounded text-sm hover:bg-gray-900 disabled:opacity-50"
        >
          {scraping ? 'Scraping...' : 'Refresh data'}
        </button>
      </div>

      {stats && (
        <div className="mb-4 flex flex-wrap gap-3 text-sm">
          <span className="bg-white border rounded-full px-3 py-1">
            {stats.total} total
          </span>
          <span className="bg-green-50 border border-green-200 text-green-800 rounded-full px-3 py-1">
            {stats.visa_friendly} visa-friendly
          </span>
          <span className="bg-blue-50 border border-blue-200 text-blue-800 rounded-full px-3 py-1">
            {stats.with_deadline} with deadlines
          </span>
          <span className="bg-red-50 border border-red-200 text-red-800 rounded-full px-3 py-1">
            {stats.expired} expired hidden
          </span>
        </div>
      )}

      <Filters onChange={setFilters} />

      {loading && <p className="mt-4 text-gray-600">Loading...</p>}
      {error && <p className="mt-4 text-red-600">{error}</p>}

      {!loading && !error && opportunities.length === 0 && (
        <p className="mt-4 text-gray-600">No opportunities found.</p>
      )}

      {!loading && !error && opportunities.length > 0 && (
        <>
          <div className="mt-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {opportunities.map((opp) => (
              <OpportunityCard key={opp.id} opp={opp} />
            ))}
          </div>
          {opportunities.length === limit && (
            <div className="mt-6 text-center">
              <button
                onClick={loadMore}
                disabled={loadingMore}
                className="bg-gray-800 text-white px-4 py-2 rounded text-sm hover:bg-gray-900 disabled:opacity-50"
              >
                {loadingMore ? 'Loading...' : 'Load more'}
              </button>
            </div>
          )}
        </>
      )}
    </main>
  )
}
