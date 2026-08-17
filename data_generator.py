"""
Data Generator Module - Secure Academic Document Sharing and Access Control System
Generates realistic datasets: users, documents, access logs, encryption records, and analytics.
"""

import json
import random
import numpy as np
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

OUTPUT_DIR = '/home/ubuntu/project/doc_sharing'

# ==================== USER PROFILES ====================
def generate_users():
    first_names = [
        'Rahul', 'Priya', 'Amit', 'Sneha', 'Vikram', 'Ananya', 'Karthik', 'Meera',
        'Arjun', 'Divya', 'Rohan', 'Kavitha', 'Suresh', 'Lakshmi', 'Manoj', 'Pooja',
        'Ajay', 'Nithya', 'Ganesh', 'Swathi', 'Ravi', 'Saranya', 'Kumar', 'Shalini',
        'Deepak', 'Madhuri', 'Tarun', 'Vani', 'Hari', 'Geetha', 'Naveen', 'Radha',
        'Praveen', 'Lalitha', 'Raju', 'Chandana', 'Mohan', 'Teja', 'Sai', 'Bhavya',
        'Nikhil', 'Varsha', 'Arun', 'Sridhar', 'Murali', 'Usha', 'Venu', 'Padma',
        'Sanjay', 'Rama', 'Krishna', 'Sujatha', 'Balaji', 'Mamatha', 'Ramesh', 'Sita',
        'Vijay', 'Chitra', 'Ajith', 'Sudha', 'Prasad', 'Indira', 'Rajesh', 'Laxmi'
    ]
    last_names = [
        'Sharma', 'Gupta', 'Singh', 'Reddy', 'Nair', 'Iyer', 'Patel', 'Kumar',
        'Das', 'Verma', 'Shah', 'Mehta', 'Rao', 'Chopra', 'Joshi', 'Agarwal'
    ]
    departments = ['CSE', 'ECE', 'EEE', 'ME', 'CE', 'IT', 'AIDS', 'CSE-AIML']
    roles = ['student', 'faculty', 'admin', 'librarian', 'hod']
    role_weights = [50, 30, 8, 7, 5]

    users = []
    for i in range(1, 151):
        fn = random.choice(first_names)
        ln = random.choice(last_names)
        role = random.choices(roles, weights=role_weights)[0]
        users.append({
            'user_id': f'USR{i:04d}',
            'name': f'{fn} {ln}',
            'role': role,
            'department': random.choice(departments) if role != 'admin' else 'Administration',
            'email': f'{fn.lower()}.{ln.lower()}@college.edu',
            'registration_date': (datetime(2024, 9, 1) + timedelta(days=random.randint(0, 180))).strftime('%Y-%m-%d'),
            'status': 'active',
            'encryption_key_id': f'KEY{i:04d}',
            'mfa_enabled': random.random() < 0.85
        })
    return users


# ==================== DOCUMENTS ====================
def generate_documents(users):
    doc_categories = [
        'Study Materials', 'Examination Papers', 'Research Reports',
        'Administrative Records', 'Course Syllabus', 'Lab Manuals',
        'Project Reports', 'Thesis', 'Certificates', 'Meeting Minutes'
    ]
    departments = ['CSE', 'ECE', 'EEE', 'ME', 'CE', 'IT', 'AIDS', 'CSE-AIML', 'General']
    security_levels = ['public', 'restricted', 'confidential', 'highly_confidential']
    formats = ['PDF', 'DOCX', 'XLSX', 'PPTX', 'TXT']

    documents = []
    for i in range(1, 301):
        cat = random.choice(doc_categories)
        sec = random.choices(security_levels, weights=[40, 30, 20, 10])[0]
        dept = random.choice(departments)

        owner_role = random.choices(['faculty', 'admin', 'hod'], weights=[60, 25, 15])[0]
        owners = [u for u in users if u['role'] == owner_role]
        owner = random.choice(owners)

        documents.append({
            'doc_id': f'DOC{i:04d}',
            'title': f'{cat} - {dept} - {random.randint(2020, 2025)}',
            'category': cat,
            'department': dept,
            'security_level': sec,
            'format': random.choice(formats),
            'size_kb': round(random.uniform(50, 5000), 1),
            'uploaded_by': owner['user_id'],
            'upload_date': (datetime(2024, 8, 1) + timedelta(days=random.randint(0, 300))).strftime('%Y-%m-%d'),
            'encrypted': True,
            'encryption_algorithm': random.choice(['AES-256', 'RSA-2048', 'ChaCha20']),
            'access_policy': sec,
            'version': random.randint(1, 5),
            'download_count': random.randint(0, 50),
            'last_accessed': (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 60))).strftime('%Y-%m-%d'),
            'checksum': f'hash{random.randint(100000, 999999)}'
        })
    return documents


# ==================== ACCESS LOGS ====================
def generate_access_logs(users, documents):
    actions = ['view', 'download', 'upload', 'edit', 'delete', 'share', 'print']
    access_logs = []

    for i in range(1, 601):
        user = random.choice(users)
        doc = random.choice(documents)
        action = random.choices(actions, weights=[35, 25, 10, 8, 3, 12, 7])[0]

        # Simulate unauthorized access attempts (5%)
        is_authorized = random.random() < 0.95

        access_logs.append({
            'log_id': f'LOG{i:04d}',
            'user_id': user['user_id'],
            'user_role': user['role'],
            'user_department': user['department'],
            'doc_id': doc['doc_id'],
            'doc_title': doc['title'],
            'doc_security_level': doc['security_level'],
            'action': action,
            'timestamp': (datetime(2025, 1, 1) + timedelta(
                days=random.randint(0, 60),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )).strftime('%Y-%m-%d %H:%M:%S'),
            'authorized': is_authorized,
            'ip_address': f'{random.randint(10, 192)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}',
            'device': random.choice(['Desktop', 'Laptop', 'Mobile', 'Tablet']),
            'department_match': user['department'] == doc['department'] or user['role'] in ['admin', 'hod'],
            'encryption_verified': is_authorized
        })
    return access_logs


# ==================== PERMISSION MATRIX ====================
def generate_permission_matrix():
    roles = ['student', 'faculty', 'admin', 'librarian', 'hod']
    security_levels = ['public', 'restricted', 'confidential', 'highly_confidential']
    actions = ['view', 'download', 'upload', 'edit', 'delete', 'share']

    permissions = []
    # Define base permissions
    perm_map = {
        'student': {'view': ['public', 'restricted'], 'download': ['public'], 'upload': [], 'edit': [], 'delete': [], 'share': []},
        'faculty': {'view': ['public', 'restricted', 'confidential'], 'download': ['public', 'restricted'], 'upload': ['public', 'restricted', 'confidential'], 'edit': ['public', 'restricted'], 'delete': [], 'share': ['public', 'restricted']},
        'admin': {'view': ['public', 'restricted', 'confidential', 'highly_confidential'], 'download': ['public', 'restricted', 'confidential'], 'upload': ['public', 'restricted', 'confidential'], 'edit': ['public', 'restricted', 'confidential'], 'delete': [], 'share': ['public', 'restricted', 'confidential']},
        'librarian': {'view': ['public', 'restricted'], 'download': ['public'], 'upload': ['public', 'restricted'], 'edit': [], 'delete': [], 'share': ['public']},
        'hod': {'view': ['public', 'restricted', 'confidential', 'highly_confidential'], 'download': ['public', 'restricted', 'confidential', 'highly_confidential'], 'upload': ['public', 'restricted', 'confidential', 'highly_confidential'], 'edit': ['public', 'restricted', 'confidential'], 'delete': [], 'share': ['public', 'restricted', 'confidential']}
    }

    for role in roles:
        for sec_level in security_levels:
            for action in actions:
                allowed = sec_level in perm_map[role][action]
                permissions.append({
                    'role': role,
                    'security_level': sec_level,
                    'action': action,
                    'allowed': allowed
                })
    return permissions


# ==================== SECURITY INCIDENTS ====================
def generate_security_incidents(access_logs):
    incidents = []
    incident_types = ['unauthorized_access', 'unauthorized_download', 'encryption_failure',
                       'permission_violation', 'suspicious_activity', 'brute_force_attempt']
    severity = ['low', 'medium', 'high', 'critical']

    unauthorized_logs = [l for l in access_logs if not l['authorized']]
    for i, log in enumerate(unauthorized_logs):
        incidents.append({
            'incident_id': f'INC{i:04d}',
            'log_id': log['log_id'],
            'user_id': log['user_id'],
            'user_role': log['user_role'],
            'incident_type': random.choice(incident_types),
            'severity': random.choices(severity, weights=[20, 35, 30, 15])[0],
            'doc_id': log['doc_id'],
            'action': log['action'],
            'timestamp': log['timestamp'],
            'ip_address': log['ip_address'],
            'status': random.choices(['resolved', 'investigating', 'closed'], weights=[40, 35, 25])[0],
            'resolution': random.choice([
                'access_revoked', 'account_suspended', 'password_reset',
                'investigation_completed', 'false_positive', 'warning_issued'
            ]) if random.random() < 0.7 else None
        })
    return incidents


# ==================== DAILY STATISTICS ====================
def generate_daily_statistics():
    stats = []
    base_date = datetime(2025, 1, 1)

    for day in range(60):
        date = (base_date + timedelta(days=day)).strftime('%Y-%m-%d')
        stats.append({
            'date': date,
            'total_accesses': random.randint(15, 50),
            'authorized_accesses': random.randint(12, 45),
            'unauthorized_attempts': random.randint(1, 8),
            'documents_uploaded': random.randint(2, 10),
            'documents_downloaded': random.randint(5, 20),
            'documents_shared': random.randint(1, 8),
            'encryption_operations': random.randint(8, 25),
            'unique_users': random.randint(10, 35),
            'security_incidents': random.randint(0, 5),
            'avg_file_size_kb': round(random.uniform(500, 2500), 1)
        })
    return stats


# ==================== ENCRYPTION METRICS ====================
def generate_encryption_metrics():
    metrics = {
        'algorithms_used': {
            'AES-256': {'count': 180, 'success_rate': 0.998, 'avg_encryption_time_ms': 12.5},
            'RSA-2048': {'count': 75, 'success_rate': 0.995, 'avg_encryption_time_ms': 45.2},
            'ChaCha20': {'count': 45, 'success_rate': 0.999, 'avg_encryption_time_ms': 8.1}
        },
        'total_encrypted_files': 300,
        'total_encryption_operations': 1250,
        'key_rotation_policy': 'Every 90 days',
        'key_management_system': 'Hardware Security Module (HSM)',
        'data_at_rest_encryption': True,
        'data_in_transit_encryption': True,
        'tls_version': 'TLS 1.3',
        'encryption_overhead': '2.5%',
        'integrity_verification': 'SHA-256 checksums',
        'zero_knowledge_architecture': False,
        'end_to_end_encryption': True
    }
    return metrics


# ==================== VERSION HISTORY ====================
def generate_version_history(documents):
    history = []
    for i, doc in enumerate(documents[:50]):
        for v in range(1, doc['version'] + 1):
            history.append({
                'version_id': f'V{doc["doc_id"]}_v{v}',
                'doc_id': doc['doc_id'],
                'version': v,
                'modified_by': f'USR{random.randint(1, 150):04d}',
                'modified_date': (datetime.strptime(doc['upload_date'], '%Y-%m-%d') +
                                  timedelta(days=random.randint(0, 15))).strftime('%Y-%m-%d'),
                'change_description': random.choice([
                    'Content updated', 'Formatting revised', 'Security classification changed',
                    'Metadata updated', 'Document restructured', 'Appendix added',
                    'Correction applied', 'New data incorporated'
                ]),
                'checksum': f'hash{random.randint(100000, 999999)}'
            })
    return history


# ==================== MAIN ====================
if __name__ == '__main__':
    print("Generating data for Document Sharing System...")

    users = generate_users()
    documents = generate_documents(users)
    access_logs = generate_access_logs(users, documents)
    permissions = generate_permission_matrix()
    incidents = generate_security_incidents(access_logs)
    daily_stats = generate_daily_statistics()
    encryption_metrics = generate_encryption_metrics()
    version_history = generate_version_history(documents)

    data = {
        'users': users,
        'documents': documents,
        'access_logs': access_logs,
        'permissions': permissions,
        'incidents': incidents,
        'daily_statistics': daily_stats,
        'encryption_metrics': encryption_metrics,
        'version_history': version_history
    }

    with open(f'{OUTPUT_DIR}/doc_sharing_data.json', 'w') as f:
        json.dump(data, f, indent=2, default=str)

    print(f"Users: {len(users)}")
    print(f"Documents: {len(documents)}")
    print(f"Access Logs: {len(access_logs)}")
    print(f"Permissions: {len(permissions)}")
    print(f"Incidents: {len(incidents)}")
    print(f"Daily Stats: {len(daily_stats)} days")
    print(f"Version History: {len(version_history)} entries")
    print(f"Encrypted Files: {encryption_metrics['total_encrypted_files']}")
    print("Data saved successfully!")
