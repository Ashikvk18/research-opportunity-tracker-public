'use client'

import { useEffect, useState } from 'react'
import { fetchOpportunities, Opportunity, OpportunityFilters } from '@/lib/api'
import Filters from '@/components/Filters'
import OpportunityCard from '@/components/OpportunityCard'

export default function Home() {
  const [opportunities, setOpportunities] = useState<Opportunity[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [filters, setFilters] = useState<OpportunityFilters>({})

  useEffect(() => {
    setLoading(true)
    setError(null)
    fetchOpportunities(filters)
      .then(setOpportunities)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false))
  }, [filters])

  return (
    <main className="max-w-6xl mx-auto p-4">
      <h1 className="text-3xl font-bold mb-4">Research Opportunities</h1>
      <p className="text-gray-600 mb-4">
        Real-time research opportunities for international CS students in the USA.
      </p>
      <Filters onChange={setFilters} />

      {loading && <p className="mt-4 text-gray-600">Loading...</p>}
      {error && <p className="mt-4 text-red-600">{error}</p>}

      {!loading && !error && opportunities.length === 0 && (
        <p className="mt-4 text-gray-600">No opportunities found.</p>
      )}

      {!loading && !error && opportunities.length > 0 && (
        <div className="mt-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {opportunities.map((opp) => (
            <OpportunityCard key={opp.id} opp={opp} />
          ))}
        </div>
      )}
    </main>
  )
}
