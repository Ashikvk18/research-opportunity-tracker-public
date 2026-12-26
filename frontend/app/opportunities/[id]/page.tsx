/** Server-rendered detail page for a single opportunity (route /opportunities/[id]). */

import Link from 'next/link'
import { fetchOpportunity } from '@/lib/api'

function Field({ label, value }: { label: string; value?: string | null }) {
  if (!value) return null
  return (
    <div>
      <dt className="text-sm font-medium text-gray-500">{label}</dt>
      <dd className="mt-1 text-sm text-gray-900 whitespace-pre-wrap">{value}</dd>
    </div>
  )
}

export default async function OpportunityDetail({
  params,
}: {
  params: { id: string }
}) {
  let opp
  try {
    opp = await fetchOpportunity(Number(params.id))
  } catch {
    return (
      <main className="max-w-3xl mx-auto p-4">
        <p className="text-gray-600">Opportunity not found.</p>
        <Link href="/" className="mt-4 inline-block text-blue-600 hover:underline">
          ← Back to opportunities
        </Link>
      </main>
    )
  }

  return (
    <main className="max-w-3xl mx-auto p-4">
      <Link href="/" className="text-sm text-blue-600 hover:underline">
        ← Back to opportunities
      </Link>

      <div className="mt-4 bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <div className="flex justify-between items-start gap-4">
          <h1 className="text-2xl font-bold text-gray-900">{opp.title}</h1>
          {opp.visa_eligibility?.toLowerCase().includes('international') && (
            <span className="shrink-0 text-xs bg-green-100 text-green-800 px-2 py-1 rounded-full">
              Intl-friendly
            </span>
          )}
        </div>
        <p className="mt-1 text-gray-600">{opp.organization}</p>

        <dl className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
          <Field label="Program type" value={opp.program_type} />
          <Field label="PI / Lab" value={opp.pi_or_lab} />
          <Field label="Location" value={opp.location} />
          <Field label="Deadline" value={opp.deadline} />
          <Field label="Stipend" value={opp.stipend} />
          <Field label="Funding" value={opp.funding} />
          <Field label="Visa eligibility" value={opp.visa_eligibility} />
          <Field label="Housing" value={opp.housing} />
          <Field label="Source" value={opp.source} />
          <Field label="Status" value={opp.status} />
          <Field label="First seen" value={opp.first_seen} />
          <Field label="Last seen" value={opp.last_seen} />
        </dl>

        {opp.description && (
          <div className="mt-6">
            <h2 className="text-sm font-medium text-gray-500">Description</h2>
            <p className="mt-1 text-sm text-gray-900 whitespace-pre-wrap">
              {opp.description}
            </p>
          </div>
        )}

        <a
          href={opp.url}
          target="_blank"
          rel="noopener noreferrer"
          className="mt-6 inline-block bg-blue-600 text-white px-4 py-2 rounded text-sm hover:bg-blue-700"
        >
          View original listing →
        </a>
      </div>
    </main>
  )
}
