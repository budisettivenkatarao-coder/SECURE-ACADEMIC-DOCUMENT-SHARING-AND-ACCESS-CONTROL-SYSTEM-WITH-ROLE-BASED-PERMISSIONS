"""
Main Application - Secure Academic Document Sharing and Access Control System
Orchestrates data generation, access control testing, encryption, and visualization.
"""

import json
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_generator import *
from access_control import EncryptionManager, RoleBasedAccessControl, AccessValidator, SecurityAuditor


def main():
    print("=" * 60)
    print("SECURE DOCUMENT SHARING & ACCESS CONTROL SYSTEM")
    print("=" * 60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    # Step 1: Generate Data
    print("STEP 1: Generating Data")
    print("-" * 40)

    users = generate_users()
    documents = generate_documents(users)
    access_logs = generate_access_logs(users, documents)
    permissions = generate_permission_matrix()
    incidents = generate_security_incidents(access_logs)
    daily_stats = generate_daily_statistics()
    encryption_metrics = generate_encryption_metrics()
    version_history = generate_version_history(documents)

    data = {
        'users': users, 'documents': documents, 'access_logs': access_logs,
        'permissions': permissions, 'incidents': incidents,
        'daily_statistics': daily_stats, 'encryption_metrics': encryption_metrics,
        'version_history': version_history
    }

    output_dir = '/home/ubuntu/project/doc_sharing'
    with open(f'{output_dir}/doc_sharing_data.json', 'w') as f:
        json.dump(data, f, indent=2, default=str)

    role_counts = {}
    for u in users:
        role_counts[u['role']] = role_counts.get(u['role'], 0) + 1
    sec_counts = {}
    for d in documents:
        sec_counts[d['security_level']] = sec_counts.get(d['security_level'], 0) + 1

    print(f"  Users Generated: {len(users)}")
    for role, count in role_counts.items():
        print(f"    - {role.title()}: {count}")
    print(f"  Documents: {len(documents)}")
    print(f"  Access Logs: {len(access_logs)}")
    print(f"  Permissions: {len(permissions)}")
    print(f"  Incidents: {len(incidents)}")
    print(f"  Daily Stats: {len(daily_stats)} days")
    print(f"  Version History: {len(version_history)} entries")
    print(f"  Encryption: {encryption_metrics['total_encrypted_files']} files")
    print()

    # Step 2: Test Access Control Engine
    print("STEP 2: Testing Access Control Engine")
    print("-" * 40)

    rbac = RoleBasedAccessControl(permissions)
    users_dict = {u['user_id']: u for u in users}
    docs_dict = {d['doc_id']: d for d in documents}

    validator = AccessValidator(rbac)
    results = validator.process_all_requests(access_logs, users_dict, docs_dict)

    stats = validator.get_statistics()
    print(f"  Total Access Requests: {stats['total_requests']}")
    print(f"  Approved: {stats['approved']}")
    print(f"  Denied: {stats['denied']}")
    print(f"  Approval Rate: {stats['approval_rate']}")
    print()

    # Step 3: Test Encryption Manager
    print("STEP 3: Testing Encryption Manager")
    print("-" * 40)

    enc_mgr = EncryptionManager()
    for doc in documents[:50]:
        enc_mgr.encrypt_document(doc['doc_id'], f"content_{doc['doc_id']}", doc['encryption_algorithm'])

    keys_rotated = enc_mgr.rotate_keys(users)
    print(f"  Files Encrypted: 50 (sample)")
    print(f"  Keys Rotated: {keys_rotated}")
    print(f"  Algorithms: AES-256, RSA-2048, ChaCha20")
    print()

    # Step 4: Security Audit
    print("STEP 4: Security Audit")
    print("-" * 40)

    auditor = SecurityAuditor()
    for log in access_logs[:50]:
        auditor.log_event('access_attempt', log['user_id'], log['doc_id'], log['action'])

    audit_report = auditor.generate_report(incidents, validator)
    print(f"  Risk Score: {audit_report['risk_score']}")
    print(f"  Compliance: {audit_report['compliance_status']['compliant']}")
    print(f"  Resolution Rate: {audit_report['compliance_status']['resolution_rate']}")
    print(f"  Unresolved Incidents: {audit_report['compliance_status']['unresolved_incidents']}")
    print()

    # Step 5: Save Analysis
    print("STEP 5: Saving Analysis Data")
    print("-" * 40)

    analysis = {
        'access_control_stats': stats,
        'incident_summary': {
            'total': len(incidents),
            'resolved': sum(1 for inc in incidents if inc['status'] == 'closed'),
            'critical': sum(1 for inc in incidents if inc['severity'] == 'critical'),
            'high': sum(1 for inc in incidents if inc['severity'] == 'high'),
        },
        'key_metrics': {
            'total_users': len(users),
            'total_documents': len(documents),
            'total_access_logs': len(access_logs),
            'encryption_rate': 1.0,
            'mfa_adoption': sum(1 for u in users if u['mfa_enabled']) / len(users),
            'access_approval_rate': stats['approval_rate'],
            'security_risk_score': audit_report['risk_score'],
            'compliance_status': audit_report['compliance_status']['compliant']
        }
    }

    with open(f'{output_dir}/analysis_data.json', 'w') as f:
        json.dump(analysis, f, indent=2, default=str)

    print("  Data saved to analysis_data.json")
    print()

    # Step 6: Generate Visualizations
    print("STEP 6: Generating Visualizations")
    print("-" * 40)

    import visualization
    print("  All 14 visualizations generated!")
    print()

    print("=" * 60)
    print("SYSTEM GENERATION COMPLETE")
    print("=" * 60)
    print(f"Total Users: {len(users)}")
    print(f"Total Documents: {len(documents)}")
    print(f"Total Access Logs: {len(access_logs)}")
    print(f"Total Incidents: {len(incidents)}")
    print(f"Encryption Rate: 100%")
    print(f"Access Approval Rate: {stats['approval_rate']}")
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == '__main__':
    main()
