#!/usr/bin/env python3
"""
Cybersecurity Assessment Tool
A comprehensive tool for assessing the security posture of target businesses
"""

import json
import argparse
import datetime
from typing import Dict, List, Any
from dataclasses import dataclass, asdict
import os


@dataclass
class AssessmentQuestion:
    """Represents a single assessment question"""
    id: str
    category: str
    question: str
    weight: int  # 1-10, importance of the question
    answer: str = ""
    score: int = 0  # 0-100
    notes: str = ""
    evidence: str = ""


@dataclass
class AssessmentResult:
    """Stores the results of an assessment"""
    business_name: str
    assessment_date: str
    assessor: str
    categories: Dict[str, float]
    overall_score: float
    risk_level: str
    questions: List[Dict[str, Any]]
    recommendations: List[str]
    critical_findings: List[str]


class CyberSecurityAssessment:
    """Main assessment tool class"""

    RISK_LEVELS = {
        (0, 40): "CRITICAL",
        (40, 60): "HIGH",
        (60, 75): "MEDIUM",
        (75, 90): "LOW",
        (90, 100): "MINIMAL"
    }

    def __init__(self):
        self.questions: List[AssessmentQuestion] = []
        self.business_name = ""
        self.assessor = ""
        self.load_assessment_questions()

    def load_assessment_questions(self):
        """Load assessment questions from configuration"""

        # Network Security Questions
        network_questions = [
            AssessmentQuestion("NET-001", "Network Security",
                "Does the organization use a properly configured firewall?", 9),
            AssessmentQuestion("NET-002", "Network Security",
                "Is network segmentation implemented (separate networks for different departments/functions)?", 8),
            AssessmentQuestion("NET-003", "Network Security",
                "Are Intrusion Detection/Prevention Systems (IDS/IPS) deployed?", 7),
            AssessmentQuestion("NET-004", "Network Security",
                "Is Wi-Fi network properly secured (WPA3, hidden SSID, separate guest network)?", 8),
            AssessmentQuestion("NET-005", "Network Security",
                "Are VPN solutions implemented for remote access?", 8),
            AssessmentQuestion("NET-006", "Network Security",
                "Is regular network vulnerability scanning performed?", 7),
            AssessmentQuestion("NET-007", "Network Security",
                "Are all network devices regularly patched and updated?", 9),
        ]

        # Application Security Questions
        app_questions = [
            AssessmentQuestion("APP-001", "Application Security",
                "Are all applications regularly updated and patched?", 9),
            AssessmentQuestion("APP-002", "Application Security",
                "Is secure coding practiced (input validation, output encoding)?", 8),
            AssessmentQuestion("APP-003", "Application Security",
                "Are security assessments performed on applications before deployment?", 7),
            AssessmentQuestion("APP-004", "Application Security",
                "Is Web Application Firewall (WAF) implemented for web applications?", 7),
            AssessmentQuestion("APP-005", "Application Security",
                "Are API security best practices followed (authentication, rate limiting)?", 8),
            AssessmentQuestion("APP-006", "Application Security",
                "Is sensitive data encrypted in transit and at rest?", 10),
        ]

        # Access Control Questions
        access_questions = [
            AssessmentQuestion("ACC-001", "Access Control",
                "Is Multi-Factor Authentication (MFA) enforced for all users?", 10),
            AssessmentQuestion("ACC-002", "Access Control",
                "Are strong password policies enforced (complexity, rotation)?", 8),
            AssessmentQuestion("ACC-003", "Access Control",
                "Is the principle of least privilege applied to user accounts?", 9),
            AssessmentQuestion("ACC-004", "Access Control",
                "Are privileged accounts properly managed and monitored?", 9),
            AssessmentQuestion("ACC-005", "Access Control",
                "Is regular access review performed to remove unnecessary permissions?", 7),
            AssessmentQuestion("ACC-006", "Access Control",
                "Are user activities logged and monitored?", 8),
        ]

        # Data Protection Questions
        data_questions = [
            AssessmentQuestion("DATA-001", "Data Protection",
                "Is sensitive data classified and labeled?", 8),
            AssessmentQuestion("DATA-002", "Data Protection",
                "Are regular backups performed and tested?", 10),
            AssessmentQuestion("DATA-003", "Data Protection",
                "Is backup data stored securely offsite or in cloud?", 9),
            AssessmentQuestion("DATA-004", "Data Protection",
                "Are data retention policies defined and enforced?", 6),
            AssessmentQuestion("DATA-005", "Data Protection",
                "Is Data Loss Prevention (DLP) solution implemented?", 7),
            AssessmentQuestion("DATA-006", "Data Protection",
                "Are secure data disposal procedures in place?", 7),
        ]

        # Compliance Questions
        compliance_questions = [
            AssessmentQuestion("COM-001", "Compliance & Policy",
                "Are information security policies documented and up to date?", 8),
            AssessmentQuestion("COM-002", "Compliance & Policy",
                "Is the organization compliant with relevant regulations (GDPR, HIPAA, PCI-DSS)?", 10),
            AssessmentQuestion("COM-003", "Compliance & Policy",
                "Are employees trained on security policies and procedures?", 8),
            AssessmentQuestion("COM-004", "Compliance & Policy",
                "Is there an acceptable use policy for IT resources?", 7),
            AssessmentQuestion("COM-005", "Compliance & Policy",
                "Are regular compliance audits conducted?", 7),
        ]

        # Incident Response Questions
        incident_questions = [
            AssessmentQuestion("INC-001", "Incident Response",
                "Is an incident response plan documented and tested?", 9),
            AssessmentQuestion("INC-002", "Incident Response",
                "Is there a designated incident response team?", 8),
            AssessmentQuestion("INC-003", "Incident Response",
                "Are security events monitored in real-time (SIEM)?", 8),
            AssessmentQuestion("INC-004", "Incident Response",
                "Is there a process for reporting security incidents?", 8),
            AssessmentQuestion("INC-005", "Incident Response",
                "Are post-incident reviews conducted to improve processes?", 7),
        ]

        # Physical Security Questions
        physical_questions = [
            AssessmentQuestion("PHY-001", "Physical Security",
                "Are server rooms and data centers physically secured?", 8),
            AssessmentQuestion("PHY-002", "Physical Security",
                "Is access to facilities controlled (badges, biometrics)?", 7),
            AssessmentQuestion("PHY-003", "Physical Security",
                "Are surveillance systems (CCTV) in place?", 6),
            AssessmentQuestion("PHY-004", "Physical Security",
                "Is visitor access logged and monitored?", 6),
            AssessmentQuestion("PHY-005", "Physical Security",
                "Are workstations configured to auto-lock when unattended?", 7),
        ]

        # Employee Awareness Questions
        awareness_questions = [
            AssessmentQuestion("AWR-001", "Security Awareness",
                "Is regular security awareness training provided to all employees?", 9),
            AssessmentQuestion("AWR-002", "Security Awareness",
                "Are phishing simulation exercises conducted?", 7),
            AssessmentQuestion("AWR-003", "Security Awareness",
                "Is there a process for employees to report suspicious activities?", 8),
            AssessmentQuestion("AWR-004", "Security Awareness",
                "Are new employees given security training during onboarding?", 8),
        ]

        # Vendor Management Questions
        vendor_questions = [
            AssessmentQuestion("VEN-001", "Vendor Management",
                "Are third-party vendors assessed for security risks?", 8),
            AssessmentQuestion("VEN-002", "Vendor Management",
                "Are security requirements included in vendor contracts?", 7),
            AssessmentQuestion("VEN-003", "Vendor Management",
                "Is vendor access to systems monitored and limited?", 8),
        ]

        # Combine all questions
        self.questions.extend(network_questions)
        self.questions.extend(app_questions)
        self.questions.extend(access_questions)
        self.questions.extend(data_questions)
        self.questions.extend(compliance_questions)
        self.questions.extend(incident_questions)
        self.questions.extend(physical_questions)
        self.questions.extend(awareness_questions)
        self.questions.extend(vendor_questions)

    def conduct_assessment(self, business_name: str, assessor: str):
        """Conduct interactive assessment"""
        self.business_name = business_name
        self.assessor = assessor

        print(f"\n{'='*80}")
        print(f"CYBERSECURITY ASSESSMENT - {business_name}")
        print(f"Assessor: {assessor}")
        print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print(f"{'='*80}\n")

        print("Instructions:")
        print("- Answer each question with a score from 0-100")
        print("  0 = Not implemented at all")
        print("  50 = Partially implemented")
        print("  100 = Fully implemented and maintained")
        print("- You can add notes and evidence for each question")
        print("- Type 'skip' to skip a question\n")

        current_category = ""
        for question in self.questions:
            if question.category != current_category:
                current_category = question.category
                print(f"\n{'─'*80}")
                print(f"Category: {current_category}")
                print(f"{'─'*80}")

            print(f"\n[{question.id}] (Weight: {question.weight}/10)")
            print(f"Q: {question.question}")

            # Get score
            while True:
                score_input = input("Score (0-100): ").strip()
                if score_input.lower() == 'skip':
                    question.score = 0
                    question.notes = "Skipped"
                    break
                try:
                    score = int(score_input)
                    if 0 <= score <= 100:
                        question.score = score
                        break
                    else:
                        print("Please enter a number between 0 and 100")
                except ValueError:
                    print("Please enter a valid number or 'skip'")

            # Get notes
            notes = input("Notes (optional, press Enter to skip): ").strip()
            if notes:
                question.notes = notes

            # Get evidence
            evidence = input("Evidence/Documentation (optional, press Enter to skip): ").strip()
            if evidence:
                question.evidence = evidence

        print("\n\nAssessment completed! Generating report...")

    def calculate_scores(self) -> AssessmentResult:
        """Calculate category scores and overall score"""
        categories = {}

        # Calculate weighted scores per category
        for question in self.questions:
            if question.category not in categories:
                categories[question.category] = {'total_weighted': 0, 'max_weight': 0}

            categories[question.category]['total_weighted'] += question.score * question.weight
            categories[question.category]['max_weight'] += 100 * question.weight

        # Calculate percentage scores
        category_scores = {}
        for category, data in categories.items():
            if data['max_weight'] > 0:
                category_scores[category] = round(
                    (data['total_weighted'] / data['max_weight']) * 100, 2
                )
            else:
                category_scores[category] = 0

        # Calculate overall score
        overall_score = round(sum(category_scores.values()) / len(category_scores), 2)

        # Determine risk level
        risk_level = "UNKNOWN"
        for score_range, level in self.RISK_LEVELS.items():
            if score_range[0] <= overall_score < score_range[1]:
                risk_level = level
                break
        if overall_score >= 90:
            risk_level = "MINIMAL"

        # Identify critical findings
        critical_findings = []
        for question in self.questions:
            if question.score < 50 and question.weight >= 8:
                critical_findings.append(
                    f"[{question.id}] {question.question} - Score: {question.score}/100"
                )

        # Generate recommendations
        recommendations = self.generate_recommendations(category_scores)

        return AssessmentResult(
            business_name=self.business_name,
            assessment_date=datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
            assessor=self.assessor,
            categories=category_scores,
            overall_score=overall_score,
            risk_level=risk_level,
            questions=[asdict(q) for q in self.questions],
            recommendations=recommendations,
            critical_findings=critical_findings
        )

    def generate_recommendations(self, category_scores: Dict[str, float]) -> List[str]:
        """Generate recommendations based on scores"""
        recommendations = []

        for category, score in category_scores.items():
            if score < 50:
                recommendations.append(
                    f"URGENT: {category} requires immediate attention (Score: {score}/100). "
                    f"Implement foundational security controls in this area."
                )
            elif score < 70:
                recommendations.append(
                    f"IMPORTANT: {category} needs improvement (Score: {score}/100). "
                    f"Review and enhance existing controls."
                )
            elif score < 85:
                recommendations.append(
                    f"MODERATE: {category} is adequate but can be improved (Score: {score}/100). "
                    f"Continue to mature security practices."
                )

        return recommendations

    def generate_report(self, result: AssessmentResult, output_format: str = "text"):
        """Generate assessment report"""
        if output_format == "json":
            return json.dumps(asdict(result), indent=2)

        # Text report
        report = []
        report.append("\n" + "="*80)
        report.append("CYBERSECURITY ASSESSMENT REPORT")
        report.append("="*80)
        report.append(f"\nBusiness: {result.business_name}")
        report.append(f"Assessment Date: {result.assessment_date}")
        report.append(f"Assessor: {result.assessor}")
        report.append(f"\nOverall Security Score: {result.overall_score}/100")
        report.append(f"Risk Level: {result.risk_level}")

        report.append("\n" + "-"*80)
        report.append("CATEGORY SCORES")
        report.append("-"*80)

        for category, score in sorted(result.categories.items(), key=lambda x: x[1]):
            bar_length = int(score / 2)
            bar = "█" * bar_length + "░" * (50 - bar_length)
            report.append(f"\n{category:25s} [{bar}] {score:5.1f}/100")

        if result.critical_findings:
            report.append("\n" + "-"*80)
            report.append("⚠️  CRITICAL FINDINGS")
            report.append("-"*80)
            for finding in result.critical_findings:
                report.append(f"\n• {finding}")

        report.append("\n" + "-"*80)
        report.append("RECOMMENDATIONS")
        report.append("-"*80)

        if result.recommendations:
            for i, rec in enumerate(result.recommendations, 1):
                report.append(f"\n{i}. {rec}")
        else:
            report.append("\nExcellent! No critical recommendations at this time.")
            report.append("Continue to maintain and improve security posture.")

        report.append("\n" + "-"*80)
        report.append("DETAILED QUESTION RESPONSES")
        report.append("-"*80)

        current_category = ""
        for q in result.questions:
            if q['category'] != current_category:
                current_category = q['category']
                report.append(f"\n\n{current_category}:")
                report.append("─" * 60)

            report.append(f"\n[{q['id']}] {q['question']}")
            report.append(f"Score: {q['score']}/100 (Weight: {q['weight']}/10)")
            if q['notes']:
                report.append(f"Notes: {q['notes']}")
            if q['evidence']:
                report.append(f"Evidence: {q['evidence']}")

        report.append("\n" + "="*80)
        report.append("END OF REPORT")
        report.append("="*80 + "\n")

        return "\n".join(report)

    def save_report(self, result: AssessmentResult, filename: str, output_format: str = "text"):
        """Save report to file"""
        report = self.generate_report(result, output_format)

        with open(filename, 'w') as f:
            f.write(report)

        print(f"\n✓ Report saved to: {filename}")

    def load_from_file(self, filename: str):
        """Load assessment from JSON file"""
        with open(filename, 'r') as f:
            data = json.load(f)

        self.business_name = data.get('business_name', '')
        self.assessor = data.get('assessor', '')

        # Load question responses
        for q_data in data.get('questions', []):
            for question in self.questions:
                if question.id == q_data['id']:
                    question.score = q_data['score']
                    question.notes = q_data.get('notes', '')
                    question.evidence = q_data.get('evidence', '')
                    break


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(
        description="Cybersecurity Assessment Tool for Target Businesses",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('-n', '--name', help='Business name being assessed', required=True)
    parser.add_argument('-a', '--assessor', help='Name of the assessor', required=True)
    parser.add_argument('-o', '--output', help='Output report filename',
                       default='assessment_report.txt')
    parser.add_argument('-f', '--format', choices=['text', 'json'],
                       default='text', help='Output format')
    parser.add_argument('--load', help='Load assessment from JSON file')

    args = parser.parse_args()

    tool = CyberSecurityAssessment()

    if args.load:
        print(f"Loading assessment from {args.load}...")
        tool.load_from_file(args.load)
        tool.business_name = args.name
        tool.assessor = args.assessor
    else:
        tool.conduct_assessment(args.name, args.assessor)

    result = tool.calculate_scores()

    # Display report
    print(tool.generate_report(result, 'text'))

    # Save report
    tool.save_report(result, args.output, args.format)

    # Also save JSON version for future reference
    json_filename = args.output.rsplit('.', 1)[0] + '.json'
    tool.save_report(result, json_filename, 'json')
    print(f"✓ JSON version saved to: {json_filename}")


if __name__ == "__main__":
    main()
