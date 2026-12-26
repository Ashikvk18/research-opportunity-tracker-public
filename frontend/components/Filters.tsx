'use client'

/** Filter form for the opportunities list; reports changes via `onChange`. */

import { useState } from 'react'
import { OpportunityFilters } from '@/lib/api'

interface FiltersProps {
  /** Called with the current filter values when "Apply Filters" is clicked. */
  onChange: (filters: OpportunityFilters) => void
}

export default function Filters({ onChange }: FiltersProps) {
  const [search, setSearch] = useState('')
  const [programType, setProgramType] = useState('')
  const [visaFriendly, setVisaFriendly] = useState('')
  const [funding, setFunding] = useState('')
  const [deadlineBefore, setDeadlineBefore] = useState('')
  const [deadlineAfter, setDeadlineAfter] = useState('')
  const [status, setStatus] = useState('')
  const [includeExpired, setIncludeExpired] = useState(false)

  const apply = () => {
    onChange({
      search: search || undefined,
      program_type: programType || undefined,
      visa_friendly: visaFriendly === '' ? undefined : visaFriendly === 'true',
      funding: funding || undefined,
      deadline_before: deadlineBefore || undefined,
      deadline_after: deadlineAfter || undefined,
      status: status || undefined,
      include_expired: includeExpired || undefined,
    })
  }

  return (
    <div className="bg-white p-4 rounded-lg shadow-sm grid grid-cols-1 md:grid-cols-4 gap-4">
      <input
        type="text"
        placeholder="Search title, org, PI..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="border rounded px-3 py-2 text-sm"
      />
      <input
        type="text"
        placeholder="Program type"
        value={programType}
        onChange={(e) => setProgramType(e.target.value)}
        className="border rounded px-3 py-2 text-sm"
      />
      <select
        value={visaFriendly}
        onChange={(e) => setVisaFriendly(e.target.value)}
        className="border rounded px-3 py-2 text-sm"
      >
        <option value="">Visa: any</option>
        <option value="true">Visa-friendly</option>
        <option value="false">Not visa-friendly</option>
      </select>
      <input
        type="text"
        placeholder="Funding / stipend"
        value={funding}
        onChange={(e) => setFunding(e.target.value)}
        className="border rounded px-3 py-2 text-sm"
      />
      <input
        type="date"
        value={deadlineAfter}
        onChange={(e) => setDeadlineAfter(e.target.value)}
        className="border rounded px-3 py-2 text-sm"
        title="Deadline after"
      />
      <input
        type="date"
        value={deadlineBefore}
        onChange={(e) => setDeadlineBefore(e.target.value)}
        className="border rounded px-3 py-2 text-sm"
        title="Deadline before"
      />
      <select
        value={status}
        onChange={(e) => setStatus(e.target.value)}
        className="border rounded px-3 py-2 text-sm"
      >
        <option value="">Status: any</option>
        <option value="new">New</option>
        <option value="updated">Updated</option>
        <option value="closed">Closed</option>
      </select>
      <label className="flex items-center gap-2 text-sm text-gray-700">
        <input
          type="checkbox"
          checked={includeExpired}
          onChange={(e) => setIncludeExpired(e.target.checked)}
          className="rounded border-gray-300"
        />
        Show expired deadlines
      </label>
      <button
        onClick={apply}
        className="bg-blue-600 text-white rounded px-4 py-2 text-sm hover:bg-blue-700"
      >
        Apply Filters
      </button>
    </div>
  )
}
