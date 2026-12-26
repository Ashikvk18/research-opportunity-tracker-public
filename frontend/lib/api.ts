/** Base URL of the FastAPI backend; override with NEXT_PUBLIC_API_URL. */
const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

/** A research opportunity as returned by GET /opportunities endpoints. */
export interface Opportunity {
  id: number
  title: string
  organization: string
  program_type?: string
  pi_or_lab?: string
  location?: string
  deadline?: string
  stipend?: string
  funding?: string
  visa_eligibility?: string
  housing?: string
  description?: string
  url: string
  source?: string
  status?: string
  first_seen?: string
  last_seen?: string
}

/** Query parameters accepted by GET /opportunities/. Empty values are omitted. */
export interface OpportunityFilters {
  program_type?: string
  visa_friendly?: boolean
  funding?: string
  deadline_before?: string
  deadline_after?: string
  search?: string
  status?: string
  include_expired?: boolean
  skip?: number
  limit?: number
}

/** Fetch opportunities matching the given filters (no-store: always fresh). */
export async function fetchOpportunities(
  filters: OpportunityFilters = {}
): Promise<Opportunity[]> {
  const params = new URLSearchParams()
  Object.entries(filters).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      params.append(key, String(value))
    }
  })
  const res = await fetch(`${API_URL}/opportunities/?${params.toString()}`, {
    cache: 'no-store',
  })
  if (!res.ok) {
    throw new Error('Failed to fetch opportunities')
  }
  return res.json()
}

/** Fetch a single opportunity by id for the detail page. */
export async function fetchOpportunity(id: number): Promise<Opportunity> {
  const res = await fetch(`${API_URL}/opportunities/${id}`, { cache: 'no-store' })
  if (!res.ok) {
    throw new Error('Failed to fetch opportunity')
  }
  return res.json()
}

/** Aggregate counts returned by GET /opportunities/stats/summary. */
export interface OpportunityStats {
  total: number
  visa_friendly: number
  with_deadline: number
  expired: number
}

/** Fetch headline stats for the chips above the opportunities grid. */
export async function fetchStats(): Promise<OpportunityStats> {
  const res = await fetch(`${API_URL}/opportunities/stats/summary`, {
    cache: 'no-store',
  })
  if (!res.ok) {
    throw new Error('Failed to fetch stats')
  }
  return res.json()
}

/** Trigger all scrapers via POST /scrape/run; returns per-scraper counts. */
export async function runScrapers(): Promise<Record<string, number | string>> {
  const res = await fetch(`${API_URL}/scrape/run`, { method: 'POST' })
  if (!res.ok) {
    throw new Error('Failed to run scrapers')
  }
  return res.json()
}
