import docx, re

doc = docx.Document(r'FINALREPORT\PART-C.docx')
text = '\n'.join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])

all_words = set(re.findall(r'\b[A-Z]{2,10}\b', text))
known_abbrs = {
    'AI': 'Artificial Intelligence',
    'API': 'Application Programming Interface',
    'AVI': 'Agronomic Vulnerability Index',
    'CNN': 'Convolutional Neural Network',
    'CPU': 'Central Processing Unit',
    'CSS': 'Cascading Style Sheets',
    'CUDA': 'Compute Unified Device Architecture',
    'DDR4': 'Double Data Rate 4 Synchronous Dynamic RAM',
    'DOM': 'Document Object Model',
    'ECE': 'Expected Calibration Error',
    'EIL': 'Economic Injury Level',
    'ET': 'Economic Threshold',
    'FAO': 'Food and Agriculture Organization of the United Nations',
    'FLOPs': 'Floating-Point Operations',
    'GDDR6': 'Graphics Double Data Rate 6 Synchronous Dynamic RAM',
    'GPU': 'Graphics Processing Unit',
    'HMAC': 'Hash-based Message Authentication Code',
    'HSV': 'Hue, Saturation, Value (Color Model)',
    'HTML': 'HyperText Markup Language',
    'HTTP': 'Hypertext Transfer Protocol',
    'ICAR': 'Indian Council of Agricultural Research',
    'IEEE': 'Institute of Electrical and Electronics Engineers',
    'IoT': 'Internet of Things',
    'IPM': 'Integrated Pest Management',
    'JPEG': 'Joint Photographic Experts Group',
    'JSON': 'JavaScript Object Notation',
    'KVK': 'Krishi Vigyan Kendra (Agricultural Science Centre)',
    'L-BFGS': 'Limited-memory Broyden–Fletcher–Goldfarb–Shanno Algorithm',
    'MobileNetV2': 'Mobile Neural Network Version 2',
    'MSP': 'Maximum Softmax Probability',
    'NCDTE': 'National Conference on Disruptive Technologies in Engineering',
    'NLL': 'Negative Log-Likelihood',
    'OOD': 'Out-of-Distribution',
    'OpenCV': 'Open Source Computer Vision Library',
    'PBKDF2': 'Password-Based Key Derivation Function 2',
    'PHI': 'Pre-Harvest Interval',
    'PIL': 'Python Imaging Library (Pillow)',
    'PNG': 'Portable Network Graphics',
    'PoW': 'Proof of Work',
    'PPE': 'Personal Protective Equipment',
    'PyTorch': 'Python Torch Deep Learning Framework',
    'RAM': 'Random Access Memory',
    'RBAC': 'Role-Based Access Control',
    'REST': 'Representational State Transfer',
    'RFC': 'Request for Comments',
    'RVITM': 'R.V. Institute of Technology and Management',
    'SDG': 'Sustainable Development Goal',
    'SHA-256': 'Secure Hash Algorithm (256-bit)',
    'SQLite': 'Structured Query Language Lite',
    'UI': 'User Interface',
    'UN': 'United Nations',
    'VRAM': 'Video Random Access Memory',
    'WBS': 'Work Breakdown Structure',
    'WebRTC': 'Web Real-Time Communication',
    'WSGI': 'Web Server Gateway Interface'
}

print(f'Total known abbreviations matching: {len(known_abbrs)}')
for k, v in sorted(known_abbrs.items()):
    cnt = len(re.findall(r'\b' + re.escape(k) + r'\b', text))
    print(f'{k:15s} | {cnt:2d} matches | {v}')
