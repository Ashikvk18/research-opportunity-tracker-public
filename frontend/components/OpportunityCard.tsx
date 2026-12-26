/** Card displaying one opportunity's key fields, visa badge, and links. */

import Link from 'next/link'
import { Opportunity } from '@/lib/api'

export default function OpportunityCard({ opp }: { opp: Opportunity }) {
  const visaFriendly = opp.visa_eligibility?.toLowerCase().includes('international')

  return (
    <div className="bg-white p-4 rounded-lg shadow-sm border border-gray-200">
      <div className="flex justify-between items-start gap-2">
        <div>
          <h3 className="text-lg font-semibold text-gray-900">{opp.title}</h3>
          <p className="text-sm text-gray-600">{opp.organization}</p>
        </div>
        {visaFriendly && (
          <span className="shrink-0 text-xs bg-green-100 text-green-800 px-2 py-1 rounded-full">
            Intl-friendly
          </span>
        )}
      </div>

      <div className="mt-3 text-sm text-gray-700 space-y-1">
        {opp.program_type && (
          <p>
            <span className="font-medium">Type:</span> {opp.program_type}
          </p>
        )}
        {opp.deadline && (
          <p>
            <span className="font-medium">Deadline:</span> {opp.deadline}
          </p>
        )}
        {opp.stipend && (
          <p>
            <span className="font-medium">Stipend:</span> {opp.stipend}
          </p>
        )}
        {opp.funding && (
          <p>
            <span className="font-medium">Funding:</span> {opp.funding}
          </p>
        )}
        {opp.location && (
          <p>
            <span className="font-medium">Location:</span> {opp.location}
          </p>
        )}
        {opp.visa_eligibility && (
          <p>
            <span className="font-medium">Visa:</span> {opp.visa_eligibility}
          </p>
        )}
      </div>

      {opp.description && (
        <p className="mt-2 text-sm text-gray-600 line-clamp-3">{opp.description}</p>
      )}

      <div className="mt-3 flex gap-4 text-sm">
        <Link href={`/opportunities/${opp.id}`} className="text-blue-600 hover:underline">
          Details
        </Link>
        <a
          href={opp.url}
          target="_blank"
          rel="noopener noreferrer"
          className="text-blue-600 hover:underline"
        >
          View original →
        </a>
      </div>
    </div>
  )
}
