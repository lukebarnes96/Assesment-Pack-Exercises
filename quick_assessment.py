#!/usr/bin/env python3
"""
Quick Cybersecurity Assessment Tool
Simplified version for rapid security posture evaluation
"""

import json
import argparse
import datetime
from typing import Dict, List


class QuickAssessment:
    """Quick assessment with yes/no/partial answers"""

    def __init__(self):
        self.questions = self.load_quick_questions()
        self.responses = {}

    def load_quick_questions(self) -> Dict[str, List[Dict]]:
        """Load simplified questions for quick assessment"""
        return {
            "Critical Controls": [
                {"id": "CC-01", "q": "Multi-Factor Authentication (MFA) enabled for all users?", "weight": 10},
                {"id": "CC-02", "q": "Regular security patches applied to all systems?", "weight": 10},
                {"id": "CC-03", "q": "Data backups performed regularly and tested?", "weight": 10},
                {"id": "CC-04", "q": "Antivirus/EDR deployed on all endpoints?", "weight": 9},
                {"id": "CC-05", "q": "Firewall properly configured and maintained?", "weight": 9},
            ],
            "Network Security": [
                {"id": "NS-01", "q": "Network segmentation implemented?", "weight": 8},
                {"id": "NS-02", "q": "VPN required for remote access?", "weight": 8},
                {"id": "NS-03", "q": "Wi-Fi network secured (WPA3)?", "weight": 7},
                {"id": "NS-04", "q": "Intrusion detection system (IDS) deployed?", "weight": 7},
            ],
            "Access Control": [
                {"id": "AC-01", "q": "Strong password policy enforced?", "weight": 8},
                {"id": "AC-02", "q": "Principle of least privilege applied?", "weight": 9},
                {"id": "AC-03", "q": "Regular access reviews conducted?", "weight": 7},
                {"id": "AC-04", "q": "Privileged accounts monitored?", "weight": 8},
            ],
            "Data Protection": [
                {"id": "DP-01", "q": "Sensitive data encrypted at rest?", "weight": 9},
                {"id": "DP-02", "q": "Sensitive data encrypted in transit (HTTPS/TLS)?", "weight": 9},
                {"id": "DP-03", "q": "Data classification system in place?", "weight": 7},
                {"id": "DP-04", "q": "Secure data disposal procedures followed?", "weight": 7},
            ],
            "Incident Response": [
                {"id": "IR-01", "q": "Incident response plan documented?", "weight": 8},
                {"id": "IR-02", "q": "Security event monitoring in place?", "weight": 8},
                {"id": "IR-03", "q": "Incident response team designated?", "weight": 7},
            ],
            "Awareness & Training": [
                {"id": "AT-01", "q": "Regular security awareness training provided?", "weight": 8},
                {"id": "AT-02", "q": "Phishing simulations conducted?", "weight": 6},
                {"id": "AT-03", "q": "Security policies documented and accessible?", "weight": 7},
            ],
            "Compliance": [
                {"id": "CM-01", "q": "Compliant with relevant regulations (GDPR, HIPAA, etc.)?", "weight": 9},
                {"id": "CM-02", "q": "Regular security audits performed?", "weight": 7},
            ]
        }

    def conduct_quick_assessment(self, business_name: str, assessor: str):
        """Run quick assessment"""
        print(f"\n{'='*70}")
        print(f"QUICK CYBERSECURITY ASSESSMENT")
        print(f"{'='*70}")
        print(f"Business: {business_name}")
        print(f"Assessor: {assessor}")
        print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print(f"\nInstructions: Answer Y (Yes/100), P (Partial/50), or N (No/0)\n")

        for category, questions in self.questions.items():
            print(f"\n{category}")
            print("─" * 70)

            for q in questions:
                while True:
                    answer = input(f"[{q['id']}] {q['q']}\n → ").strip().upper()

                    if answer in ['Y', 'YES']:
                        self.responses[q['id']] = {'score': 100, 'weight': q['weight'], 'category': category}
                        break
                    elif answer in ['P', 'PARTIAL']:
                        self.responses[q['id']] = {'score': 50, 'weight': q['weight'], 'category': category}
                        break
                    elif answer in ['N', 'NO']:
                        self.responses[q['id']] = {'score': 0, 'weight': q['weight'], 'category': category}
                        break
                    else:
                        print("Please enter Y, P, or N")

    def calculate_results(self) -> Dict:
        """Calculate assessment results"""
        category_scores = {}
        category_weights = {}

        for qid, data in self.responses.items():
            cat = data['category']
            if cat not in category_scores:
                category_scores[cat] = 0
                category_weights[cat] = 0

            category_scores[cat] += data['score'] * data['weight']
            category_weights[cat] += 100 * data['weight']

        # Calculate percentages
        results = {}
        for cat in category_scores:
            if category_weights[cat] > 0:
                results[cat] = round((category_scores[cat] / category_weights[cat]) * 100, 1)

        overall = round(sum(results.values()) / len(results), 1) if results else 0

        return {
            'category_scores': results,
            'overall_score': overall,
            'risk_level': self.get_risk_level(overall)
        }

    def get_risk_level(self, score: float) -> str:
        """Determine risk level from score"""
        if score >= 90:
            return "MINIMAL"
        elif score >= 75:
            return "LOW"
        elif score >= 60:
            return "MEDIUM"
        elif score >= 40:
            return "HIGH"
        else:
            return "CRITICAL"

    def generate_report(self, business_name: str, assessor: str, results: Dict) -> str:
        """Generate quick report"""
        report = []
        report.append("\n" + "="*70)
        report.append("QUICK CYBERSECURITY ASSESSMENT REPORT")
        report.append("="*70)
        report.append(f"Business: {business_name}")
        report.append(f"Assessor: {assessor}")
        report.append(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
        report.append(f"\nOVERALL SCORE: {results['overall_score']}/100")
        report.append(f"RISK LEVEL: {results['risk_level']}")

        report.append("\n" + "-"*70)
        report.append("CATEGORY SCORES")
        report.append("-"*70)

        for cat, score in sorted(results['category_scores'].items(), key=lambda x: x[1]):
            bar_length = int(score / 2)
            bar = "█" * bar_length + "░" * (35 - bar_length)
            status = "✓" if score >= 75 else "⚠" if score >= 50 else "✗"
            report.append(f"{status} {cat:25s} [{bar}] {score:5.1f}/100")

        report.append("\n" + "-"*70)
        report.append("RECOMMENDATIONS")
        report.append("-"*70)

        for cat, score in results['category_scores'].items():
            if score < 60:
                report.append(f"\n⚠ {cat}: NEEDS IMMEDIATE ATTENTION (Score: {score}/100)")

        report.append("\n" + "="*70 + "\n")

        return "\n".join(report)


def main():
    parser = argparse.ArgumentParser(description="Quick Cybersecurity Assessment Tool")
    parser.add_argument('-n', '--name', required=True, help='Business name')
    parser.add_argument('-a', '--assessor', required=True, help='Assessor name')
    parser.add_argument('-o', '--output', default='quick_assessment.txt', help='Output file')

    args = parser.parse_args()

    tool = QuickAssessment()
    tool.conduct_quick_assessment(args.name, args.assessor)

    results = tool.calculate_results()
    report = tool.generate_report(args.name, args.assessor, results)

    print(report)

    with open(args.output, 'w') as f:
        f.write(report)

    print(f"✓ Report saved to: {args.output}\n")


if __name__ == "__main__":
    main()
