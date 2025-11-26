# Cybersecurity Assessment Tool

A comprehensive tool for assessing the security posture of target businesses. This tool helps security professionals, auditors, and consultants evaluate organizational cybersecurity controls across multiple domains.

## Features

- **Comprehensive Assessment**: 60+ security questions across 9 categories
- **Quick Assessment Mode**: Rapid evaluation with yes/no/partial responses
- **Weighted Scoring**: Questions weighted by importance (1-10 scale)
- **Risk Classification**: Automatic risk level determination (Critical to Minimal)
- **Detailed Reporting**: Text and JSON format reports
- **Category Analysis**: Individual scoring for each security domain
- **Critical Findings**: Automatic identification of high-risk gaps
- **Recommendations**: Actionable security improvement suggestions

## Assessment Categories

1. **Network Security** - Firewalls, segmentation, IDS/IPS, VPN, vulnerability scanning
2. **Application Security** - Patch management, secure coding, WAF, API security
3. **Access Control** - MFA, password policies, least privilege, privileged account management
4. **Data Protection** - Encryption, backups, DLP, data classification
5. **Compliance & Policy** - Regulations (GDPR, HIPAA, PCI-DSS), policies, training
6. **Incident Response** - IR plans, SIEM, incident teams, monitoring
7. **Physical Security** - Facility access, surveillance, device security
8. **Security Awareness** - Training, phishing simulations, reporting processes
9. **Vendor Management** - Third-party risk, contracts, vendor access

## Installation

### Prerequisites

- Python 3.7 or higher

### Setup

```bash
# Make scripts executable
chmod +x cyber_assessment_tool.py
chmod +x quick_assessment.py

# No additional dependencies required - uses Python standard library only
```

## Usage

### Full Assessment Mode

The full assessment provides detailed evaluation with 60+ questions:

```bash
python3 cyber_assessment_tool.py \
  --name "Acme Corporation" \
  --assessor "John Smith" \
  --output acme_assessment.txt \
  --format text
```

**Interactive Process:**
- Each question requires a score from 0-100
  - 0 = Not implemented at all
  - 50 = Partially implemented
  - 100 = Fully implemented and maintained
- Add optional notes and evidence for each question
- Type 'skip' to skip any question

**Example Session:**
```
[NET-001] (Weight: 9/10)
Q: Does the organization use a properly configured firewall?
Score (0-100): 85
Notes (optional): Cisco ASA firewall, reviewed quarterly
Evidence (optional): Last review: 2025-10-15

[NET-002] (Weight: 8/10)
Q: Is network segmentation implemented?
Score (0-100): 60
Notes (optional): Partial segmentation, needs improvement
```

### Quick Assessment Mode

For rapid evaluations with yes/no/partial answers:

```bash
python3 quick_assessment.py \
  --name "Beta Industries" \
  --assessor "Jane Doe" \
  --output beta_quick.txt
```

**Interactive Process:**
- Answer Y (Yes/100), P (Partial/50), or N (No/0)
- Faster than full assessment
- 30+ critical questions

**Example Session:**
```
Critical Controls
──────────────────────────────────────────────────────────────────────
[CC-01] Multi-Factor Authentication (MFA) enabled for all users?
 → Y

[CC-02] Regular security patches applied to all systems?
 → P

[CC-03] Data backups performed regularly and tested?
 → Y
```

### Command-Line Options

#### cyber_assessment_tool.py

| Option | Description | Required |
|--------|-------------|----------|
| `-n, --name` | Business name being assessed | Yes |
| `-a, --assessor` | Name of the assessor | Yes |
| `-o, --output` | Output report filename | No (default: assessment_report.txt) |
| `-f, --format` | Output format: text or json | No (default: text) |
| `--load` | Load previous assessment from JSON | No |

#### quick_assessment.py

| Option | Description | Required |
|--------|-------------|----------|
| `-n, --name` | Business name being assessed | Yes |
| `-a, --assessor` | Name of the assessor | Yes |
| `-o, --output` | Output report filename | No (default: quick_assessment.txt) |

## Understanding the Results

### Overall Score Scale

| Score Range | Risk Level | Meaning |
|-------------|------------|---------|
| 90-100 | MINIMAL | Excellent security posture |
| 75-89 | LOW | Good security, minor improvements needed |
| 60-74 | MEDIUM | Adequate security, notable gaps exist |
| 40-59 | HIGH | Significant security concerns |
| 0-39 | CRITICAL | Severe security deficiencies |

### Report Components

1. **Overall Security Score**: Weighted average across all categories
2. **Risk Level**: Classification based on overall score
3. **Category Scores**: Individual scores for each security domain
4. **Critical Findings**: Low-scoring high-importance items (score < 50, weight ≥ 8)
5. **Recommendations**: Prioritized action items based on scores
6. **Detailed Responses**: Complete record of all answers

### Sample Report Output

```
================================================================================
CYBERSECURITY ASSESSMENT REPORT
================================================================================

Business: Acme Corporation
Assessment Date: 2025-11-26 14:30
Assessor: John Smith

Overall Security Score: 72.5/100
Risk Level: MEDIUM

────────────────────────────────────────────────────────────────────────────────
CATEGORY SCORES
────────────────────────────────────────────────────────────────────────────────

Physical Security         [████████████████████████████░░░░░░░░░░░░░░░░░░░░]  56.0/100
Vendor Management         [███████████████████████████████░░░░░░░░░░░░░░░░░]  62.3/100
Security Awareness        [█████████████████████████████████░░░░░░░░░░░░░░░]  66.7/100
Network Security          [██████████████████████████████████████░░░░░░░░░░]  72.1/100
Data Protection           [███████████████████████████████████████░░░░░░░░░]  74.2/100
Incident Response         [████████████████████████████████████████░░░░░░░░]  76.5/100
Application Security      [█████████████████████████████████████████░░░░░░░]  78.3/100
Access Control            [██████████████████████████████████████████░░░░░░]  80.0/100
Compliance & Policy       [████████████████████████████████████████████░░░░]  84.0/100

────────────────────────────────────────────────────────────────────────────────
⚠️  CRITICAL FINDINGS
────────────────────────────────────────────────────────────────────────────────

• [NET-002] Is network segmentation implemented? - Score: 40/100
• [DATA-002] Are regular backups performed and tested? - Score: 35/100

────────────────────────────────────────────────────────────────────────────────
RECOMMENDATIONS
────────────────────────────────────────────────────────────────────────────────

1. URGENT: Physical Security requires immediate attention (Score: 56/100).
   Implement foundational security controls in this area.

2. IMPORTANT: Vendor Management needs improvement (Score: 62.3/100).
   Review and enhance existing controls.

3. MODERATE: Security Awareness is adequate but can be improved (Score: 66.7/100).
   Continue to mature security practices.
```

## Use Cases

### 1. Initial Security Assessment
Conduct comprehensive evaluation of a new client or business unit:
```bash
python3 cyber_assessment_tool.py -n "New Client Inc" -a "Your Name"
```

### 2. Quick Security Check
Rapid assessment for small businesses or pre-screening:
```bash
python3 quick_assessment.py -n "Small Business LLC" -a "Your Name"
```

### 3. Progress Tracking
Re-assess after implementing improvements:
```bash
# Initial assessment
python3 cyber_assessment_tool.py -n "Company" -a "Assessor" -o initial.txt

# After 6 months of improvements
python3 cyber_assessment_tool.py -n "Company" -a "Assessor" -o followup.txt

# Compare results
diff initial.txt followup.txt
```

### 4. Compliance Audits
Focus on compliance-related questions and generate reports for auditors:
```bash
python3 cyber_assessment_tool.py -n "Regulated Corp" -a "Auditor" -f json
```

### 5. Vendor Risk Assessment
Evaluate security posture of third-party vendors:
```bash
python3 quick_assessment.py -n "Vendor XYZ" -a "Procurement Team"
```

## Best Practices

### Before the Assessment

1. **Schedule adequate time**: Full assessment takes 45-90 minutes
2. **Gather documentation**: Have policies, procedures, and evidence ready
3. **Involve stakeholders**: Include IT, security, and compliance teams
4. **Review questions**: Familiarize yourself with assessment categories

### During the Assessment

1. **Be objective**: Score based on actual implementation, not intentions
2. **Document evidence**: Record specific details in notes field
3. **Ask for proof**: Request documentation or demonstrations
4. **Consider maturity**: Evaluate not just existence but effectiveness
5. **Note exceptions**: Document any compensating controls

### Scoring Guidelines

| Score | Implementation Level |
|-------|---------------------|
| 90-100 | Fully implemented, documented, tested, and regularly reviewed |
| 70-89 | Implemented and documented, with some testing/review |
| 50-69 | Partially implemented, may lack documentation or consistency |
| 25-49 | Minimal implementation, significant gaps |
| 0-24 | Not implemented or severely inadequate |

### After the Assessment

1. **Review findings**: Discuss critical issues with stakeholders
2. **Prioritize remediation**: Focus on critical findings first
3. **Create action plan**: Assign owners and timelines
4. **Schedule follow-up**: Plan re-assessment after improvements
5. **Maintain records**: Keep assessment reports for compliance

## Security and Privacy

- **Data Sensitivity**: Assessment results may contain sensitive information
- **Storage**: Store reports securely with appropriate access controls
- **Transmission**: Use encrypted channels when sharing reports
- **Retention**: Follow your organization's data retention policies
- **Access Control**: Limit access to assessment results to authorized personnel

## Customization

### Adding Custom Questions

Edit `cyber_assessment_tool.py` and add questions to the `load_assessment_questions()` method:

```python
custom_questions = [
    AssessmentQuestion("CUS-001", "Custom Category",
        "Your custom question here?", 8),
]
self.questions.extend(custom_questions)
```

### Modifying Risk Thresholds

Adjust the `RISK_LEVELS` dictionary:

```python
RISK_LEVELS = {
    (0, 50): "CRITICAL",    # Adjust thresholds as needed
    (50, 70): "HIGH",
    (70, 85): "MEDIUM",
    (85, 95): "LOW",
    (95, 100): "MINIMAL"
}
```

### Custom Recommendations

Modify the `generate_recommendations()` method to add industry-specific guidance.

## Output Formats

### Text Format
- Human-readable report
- Includes visual progress bars
- Suitable for presentations and documentation

### JSON Format
- Machine-readable format
- Enables integration with other tools
- Facilitates automated analysis and trending

```json
{
  "business_name": "Acme Corporation",
  "assessment_date": "2025-11-26 14:30",
  "overall_score": 72.5,
  "risk_level": "MEDIUM",
  "categories": {
    "Network Security": 72.1,
    "Application Security": 78.3
  },
  "critical_findings": [...],
  "recommendations": [...]
}
```

## Troubleshooting

### Issue: "Permission denied" error
```bash
chmod +x cyber_assessment_tool.py quick_assessment.py
```

### Issue: Assessment takes too long
Use quick assessment mode for initial screening:
```bash
python3 quick_assessment.py -n "Business" -a "Assessor"
```

### Issue: Need to pause and resume
The full assessment doesn't support pause/resume, but you can:
1. Take notes externally
2. Use the `--load` option to load a previous JSON report
3. Complete in multiple sessions by category

## License and Disclaimer

This tool is provided for authorized security assessment purposes only. Users are responsible for:

- Obtaining proper authorization before assessing any organization
- Complying with applicable laws and regulations
- Maintaining confidentiality of assessment results
- Using results constructively to improve security posture

The tool provides guidance but does not guarantee security or compliance. Professional security expertise should be applied when interpreting results.

## Support and Contribution

For issues, improvements, or questions:
- Review this documentation
- Check that you're using Python 3.7+
- Verify all command-line arguments are correct
- Ensure proper authorization for assessments

## Version History

- **v1.0** (2025-11-26)
  - Initial release
  - 60+ assessment questions
  - 9 security categories
  - Text and JSON output formats
  - Quick assessment mode
  - Weighted scoring system
  - Automated recommendations

---

**Remember**: This tool is a framework for structured assessment. Always apply professional judgment and consider the specific context of each organization being assessed.
