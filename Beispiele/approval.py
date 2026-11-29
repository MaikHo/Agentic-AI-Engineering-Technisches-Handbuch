"""Didaktische Bindung einer Freigabe an eine konkrete Aktion.
Kein Produktions-Autorisierungssystem; keine externe Aktion wird ausgeführt.
"""
from dataclasses import dataclass, asdict, replace
from hashlib import sha256
import json
import unittest


@dataclass(frozen=True)
class Proposal:
    task_id: str
    action: str
    resource: str
    payload: str

    def digest(self):
        canonical = json.dumps(asdict(self), sort_keys=True, separators=(',', ':'), ensure_ascii=False)
        return sha256(canonical.encode('utf-8')).hexdigest()


@dataclass(frozen=True)
class Approval:
    user: str
    proposal_digest: str
    expires_at: int


def allowed(proposal, approval, authenticated_user, now, permitted_resources):
    return (approval.user == authenticated_user
            and now < approval.expires_at
            and approval.proposal_digest == proposal.digest()
            and proposal.action == 'write_draft'
            and proposal.resource in permitted_resources)


class ApprovalTests(unittest.TestCase):
    def test_bound_to_action(self):
        p = Proposal('T-1', 'write_draft', 'draft-1', 'approved text')
        a = Approval('alice', p.digest(), 200)
        self.assertTrue(allowed(p, a, 'alice', 100, {'draft-1'}))
        for altered in (replace(p, payload='changed'), replace(p, resource='draft-2'), replace(p, task_id='T-2')):
            self.assertFalse(allowed(altered, a, 'alice', 100, {'draft-1', 'draft-2'}))
        self.assertFalse(allowed(p, a, 'bob', 100, {'draft-1'}))
        self.assertFalse(allowed(p, a, 'alice', 200, {'draft-1'}))
        self.assertFalse(allowed(p, a, 'alice', 100, set()))


if __name__ == '__main__':
    unittest.main()
