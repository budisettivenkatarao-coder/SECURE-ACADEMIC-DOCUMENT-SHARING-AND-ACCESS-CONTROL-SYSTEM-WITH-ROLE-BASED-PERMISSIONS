"""
Access Control Engine - Secure Academic Document Sharing and Access Control System
Implements RBAC, encryption management, and access validation.
"""

import json
import hashlib
import random
import os


class EncryptionManager:
    """Manages document encryption and key operations"""

    def __init__(self):
        self.encryption_log = []
        self.algorithms = {
            'AES-256': {'key_length': 256, 'mode': 'CBC'},
            'RSA-2048': {'key_length': 2048, 'mode': 'OAEP'},
            'ChaCha20': {'key_length': 256, 'mode': 'Poly1305'}
        }

    def encrypt_document(self, doc_id, content, algorithm='AES-256'):
        """Simulate document encryption"""
        key = hashlib.sha256(f'key_{doc_id}'.encode()).hexdigest()[:32]
        encrypted_hash = hashlib.sha256(f'{content}_{key}'.encode()).hexdigest()
        checksum = hashlib.sha256(content.encode()).hexdigest()

        self.encryption_log.append({
            'doc_id': doc_id,
            'algorithm': algorithm,
            'key_length': self.algorithms[algorithm]['key_length'],
            'encrypted_hash': encrypted_hash[:16],
            'checksum': checksum[:16],
            'status': 'success',
            'timestamp': '2025-01-15'
        })
        return encrypted_hash, checksum

    def verify_integrity(self, doc_id, content, expected_checksum):
        """Verify document integrity using checksum"""
        actual_checksum = hashlib.sha256(content.encode()).hexdigest()
        return actual_checksum[:16] == expected_checksum[:16]

    def rotate_keys(self, users):
        """Simulate key rotation for all users"""
        rotated = 0
        for user in users:
            old_key = user.get('encryption_key_id', '')
            new_key = hashlib.sha256(f'new_{old_key}'.encode()).hexdigest()[:8]
            user['encryption_key_id'] = f'KEY_{new_key}'
            rotated += 1
        return rotated


class RoleBasedAccessControl:
    """Implements RBAC for document access control"""

    def __init__(self, permissions):
        self.permissions = permissions
        self.access_matrix = self._build_matrix()

    def _build_matrix(self):
        matrix = {}
        for p in self.permissions:
            key = (p['role'], p['security_level'], p['action'])
            matrix[key] = p['allowed']
        return matrix

    def check_access(self, user_role, security_level, action):
        """Check if a role has permission to perform an action on a security level"""
        key = (user_role, security_level, action)
        return self.access_matrix.get(key, False)

    def evaluate_access_request(self, user, document, action):
        """Evaluate a complete access request"""
        role = user['role']
        sec_level = document['security_level']
        dept_match = user['department'] == document['department'] or role in ['admin', 'hod']

        permission_granted = self.check_access(role, sec_level, action)

        return {
            'authorized': permission_granted,
            'role': role,
            'action': action,
            'security_level': sec_level,
            'department_match': dept_match,
            'requires_override': permission_granted and not dept_match
        }

    def get_role_permissions(self, role):
        """Get all permissions for a specific role"""
        perms = {}
        for p in self.permissions:
            if p['role'] == role:
                key = f"{p['security_level']}_{p['action']}"
                perms[key] = p['allowed']
        return perms


class AccessValidator:
    """Validates access requests against security policies"""

    def __init__(self, rbac):
        self.rbac = rbac
        self.validation_log = []
        self.denied_requests = []
        self.approved_requests = []

    def validate_request(self, user, document, action):
        """Validate an access request"""
        # Check basic access
        result = self.rbac.evaluate_access_request(user, document, action)

        # Check MFA requirement
        if not user.get('mfa_enabled', False) and document['security_level'] in ['confidential', 'highly_confidential']:
            result['authorized'] = False
            result['reason'] = 'MFA_required'

        # Check department match
        if not result['department_match'] and not result['requires_override']:
            if not result['authorized']:
                result['reason'] = 'department_mismatch'

        # Log the request
        self.validation_log.append({
            'user_id': user['user_id'],
            'doc_id': document['doc_id'],
            'action': action,
            'authorized': result['authorized'],
            'reason': result.get('reason', 'approved')
        })

        if result['authorized']:
            self.approved_requests.append(result)
        else:
            self.denied_requests.append(result)

        return result

    def process_all_requests(self, access_logs, users_dict, documents_dict):
        """Process all access log entries through the validator"""
        results = []
        for log in access_logs:
            user = users_dict.get(log['user_id'], None)
            doc = documents_dict.get(log['doc_id'], None)
            if user and doc:
                result = self.validate_request(user, doc, log['action'])
                results.append(result)
        return results

    def get_statistics(self):
        total = len(self.validation_log)
        if total == 0:
            return {}
        approved = len(self.approved_requests)
        denied = len(self.denied_requests)
        return {
            'total_requests': total,
            'approved': approved,
            'denied': denied,
            'approval_rate': round(approved / total, 4) if total > 0 else 0,
            'denial_rate': round(denied / total, 4) if total > 0 else 0
        }


class SecurityAuditor:
    """Generates security audit reports"""

    def __init__(self):
        self.audit_trail = []

    def log_event(self, event_type, user_id, doc_id, details):
        """Log a security event"""
        self.audit_trail.append({
            'event_type': event_type,
            'user_id': user_id,
            'doc_id': doc_id,
            'details': details,
            'timestamp': '2025-01-15'
        })

    def generate_report(self, incidents, access_validator):
        """Generate a comprehensive security audit report"""
        stats = access_validator.get_statistics()
        return {
            'total_audit_events': len(self.audit_trail),
            'security_incidents': len(incidents),
            'access_statistics': stats,
            'risk_score': self._calculate_risk_score(incidents),
            'compliance_status': self._check_compliance(incidents)
        }

    def _calculate_risk_score(self, incidents):
        if not incidents:
            return 0.0
        critical = sum(1 for inc in incidents if inc['severity'] == 'critical')
        high = sum(1 for inc in incidents if inc['severity'] == 'high')
        medium = sum(1 for inc in incidents if inc['severity'] == 'medium')
        low = sum(1 for inc in incidents if inc['severity'] == 'low')
        score = (critical * 4 + high * 3 + medium * 2 + low * 1) / max(len(incidents), 1)
        return round(min(score / 4, 1.0), 4)

    def _check_compliance(self, incidents):
        unresolved = sum(1 for inc in incidents if inc['status'] != 'closed')
        total = len(incidents)
        resolution_rate = (total - unresolved) / max(total, 1)
        return {
            'compliant': resolution_rate >= 0.7,
            'resolution_rate': round(resolution_rate, 4),
            'unresolved_incidents': unresolved
        }


if __name__ == '__main__':
    print("Testing Access Control Engine...")

    with open('/home/ubuntu/project/doc_sharing/doc_sharing_data.json', 'r') as f:
        data = json.load(f)

    # Initialize RBAC
    rbac = RoleBasedAccessControl(data['permissions'])

    # Test access control
    test_users = data['users'][:10]
    test_docs = data['documents'][:10]

    print("\nAccess Control Tests:")
    for user in test_users:
        for doc in test_docs[:3]:
            for action in ['view', 'download', 'upload']:
                result = rbac.evaluate_access_request(user, doc, action)
                if not result['authorized']:
                    print(f"  DENIED: {user['role']} -> {doc['security_level']} ({action})")

    # Build user/doc dictionaries
    users_dict = {u['user_id']: u for u in data['users']}
    docs_dict = {d['doc_id']: d for d in data['documents']}

    # Initialize validator
    validator = AccessValidator(rbac)
    results = validator.process_all_requests(data['access_logs'], users_dict, docs_dict)

    stats = validator.get_statistics()
    print(f"\nValidation Statistics:")
    print(f"  Total Requests: {stats['total_requests']}")
    print(f"  Approved: {stats['approved']}")
    print(f"  Denied: {stats['denied']}")
    print(f"  Approval Rate: {stats['approval_rate']}")

    # Initialize auditor
    auditor = SecurityAuditor()
    for log in data['access_logs'][:20]:
        auditor.log_event('access_attempt', log['user_id'], log['doc_id'], log['action'])

    report = auditor.generate_report(data['incidents'], validator)
    print(f"\nSecurity Audit Report:")
    print(f"  Risk Score: {report['risk_score']}")
    print(f"  Compliance: {report['compliance_status']['compliant']}")
    print(f"  Resolution Rate: {report['compliance_status']['resolution_rate']}")

    print("\nAccess Control Engine test complete!")
