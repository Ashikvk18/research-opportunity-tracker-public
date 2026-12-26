const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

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

export interface OpportunityFilters {
  program_type?: string
  visa_friendly?: boolean
  funding?: string
  deadline_before?: string
  deadline_after?: string
  search?: string
  status?: string
  skip?: number
  limit?: number
}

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

export async function fetchOpportunity(id: number): Promise<Opportunity> {
  const res = await fetch(`${API_URL}/opportunities/${id}`, { cache: 'no-store' })
  if (!res.ok) {
    throw new Error('Failed to fetch opportunity')
  }
  return res.json()
}

export interface OpportunityStats {
  total: number
  visa_friendly: number
  with_deadline: number
}

export async function fetchStats(): Promise<OpportunityStats> {
  const res = await fetch(`${API_URL}/opportunities/stats/summary`, {
    cache: 'no-store',
  })
  if (!res.ok) {
    throw new Error('Failed to fetch stats')
  }
  return res.json()
}

export async function runScrapers(): Promise<Record<string, number | string>> {
  const res = await fetch(`${API_URL}/scrape/run`, { method: 'POST' })
  if (!res.ok) {
    throw new Error('Failed to run scrapers')
  }
  return res.json()
}
