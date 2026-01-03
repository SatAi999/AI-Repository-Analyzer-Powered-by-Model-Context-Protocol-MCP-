"""
Example usage of the Repository Analyzer
"""

from pathlib import Path
from analyzers import CodeSmellDetector, ArchitectureAnalyzer, SecurityAnalyzer


def analyze_repository(repo_path: str):
    """
    Complete repository analysis example
    
    Args:
        repo_path: Absolute path to the repository
    """
    print(f"🔍 Analyzing repository: {repo_path}\n")
    
    # Validate path
    if not Path(repo_path).exists():
        print(f"❌ Error: Repository not found at {repo_path}")
        return
    
    print("=" * 80)
    print("ARCHITECTURE ANALYSIS")
    print("=" * 80)
    
    # Architecture Analysis
    arch_analyzer = ArchitectureAnalyzer(repo_path)
    architecture = arch_analyzer.analyze()
    
    print(f"\n📦 Project Type: {architecture['project_type']}")
    print(f"🏛️  Architectural Style: {architecture['architectural_style']['style']}")
    print(f"   Description: {architecture['architectural_style']['description']}")
    
    print(f"\n📊 Metrics:")
    metrics = architecture['metrics']
    print(f"   Files: {metrics['total_files']}")
    print(f"   Lines of Code: {metrics['total_lines']:,}")
    print(f"   Classes: {metrics['total_classes']}")
    print(f"   Functions: {metrics['total_functions']}")
    print(f"   Avg Lines/File: {metrics['avg_lines_per_file']}")
    
    if architecture['design_patterns']:
        print(f"\n🎨 Design Patterns Detected:")
        for pattern in architecture['design_patterns']:
            print(f"   ✓ {pattern['pattern']} ({pattern['confidence']} confidence)")
            print(f"     → {pattern['evidence']}")
    
    if architecture['entry_points']:
        print(f"\n🚪 Entry Points:")
        for ep in architecture['entry_points'][:5]:
            print(f"   • {ep['file']}")
    
    # Code Smells Detection
    print("\n" + "=" * 80)
    print("CODE SMELLS ANALYSIS")
    print("=" * 80 + "\n")
    
    smell_detector = CodeSmellDetector(repo_path)
    smells = smell_detector.analyze()
    
    if not smells:
        print("✨ No significant code smells detected! Code quality is excellent.\n")
    else:
        # Group by severity
        severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
        for smell in smells:
            severity_counts[smell.severity] += 1
        
        print(f"Total Issues: {len(smells)}")
        print(f"   🔴 Critical: {severity_counts['critical']}")
        print(f"   🟠 High: {severity_counts['high']}")
        print(f"   🟡 Medium: {severity_counts['medium']}")
        print(f"   🔵 Low: {severity_counts['low']}\n")
        
        # Show top 5 critical/high issues
        top_smells = [s for s in smells if s.severity in ['critical', 'high']][:5]
        if top_smells:
            print("Top Priority Issues:")
            for i, smell in enumerate(top_smells, 1):
                print(f"\n{i}. {smell.smell_type} [{smell.severity.upper()}]")
                print(f"   File: {smell.file_path}:{smell.line_number}")
                print(f"   Issue: {smell.description}")
                print(f"   Fix: {smell.suggestion}")
    
    # Security Analysis
    print("\n" + "=" * 80)
    print("SECURITY ANALYSIS")
    print("=" * 80 + "\n")
    
    security_analyzer = SecurityAnalyzer(repo_path)
    issues = security_analyzer.analyze()
    
    if not issues:
        print("✅ No security issues detected! Code appears secure.\n")
    else:
        # Group by severity
        sec_severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
        for issue in issues:
            sec_severity_counts[issue.severity] += 1
        
        print(f"Total Security Issues: {len(issues)}")
        print(f"   🔴 Critical: {sec_severity_counts['critical']}")
        print(f"   🟠 High: {sec_severity_counts['high']}")
        print(f"   🟡 Medium: {sec_severity_counts['medium']}")
        print(f"   🔵 Low: {sec_severity_counts['low']}\n")
        
        # Show all critical issues
        critical_issues = [i for i in issues if i.severity == 'critical']
        if critical_issues:
            print("⚠️  CRITICAL SECURITY ISSUES:")
            for i, issue in enumerate(critical_issues, 1):
                print(f"\n{i}. {issue.issue_type}")
                print(f"   File: {issue.file_path}:{issue.line_number}")
                print(f"   Description: {issue.description}")
                print(f"   Fix: {issue.recommendation}")
                if issue.cwe_id:
                    print(f"   CWE: {issue.cwe_id}")
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY & RECOMMENDATIONS")
    print("=" * 80 + "\n")
    
    total_issues = len(smells) + len(issues)
    critical_count = len([s for s in smells if s.severity == 'critical']) + \
                    len([i for i in issues if i.severity == 'critical'])
    
    health_score = max(0, 100 - (critical_count * 20 + total_issues * 2))
    
    print(f"📊 Repository Health Score: {health_score}/100")
    
    if health_score >= 90:
        print("✅ EXCELLENT - Production ready!")
    elif health_score >= 70:
        print("⭐ GOOD - Minor improvements recommended")
    elif health_score >= 50:
        print("⚠️  NEEDS WORK - Address issues before deployment")
    else:
        print("❌ CRITICAL - Major issues must be resolved")
    
    print(f"\n💡 Recommendations:")
    
    if critical_count > 0:
        print(f"   1. 🚨 FIX {critical_count} CRITICAL ISSUES IMMEDIATELY")
    
    if len(smells) > 0:
        print(f"   2. Refactor code to address {len(smells)} code smell(s)")
    
    if len(issues) > 0:
        print(f"   3. Resolve {len(issues)} security issue(s)")
    
    if health_score >= 90:
        print("   • Maintain current code quality standards")
        print("   • Consider adding more tests")
        print("   • Document architecture decisions")
    
    print("\n" + "=" * 80)
    print("Analysis complete! ✨")
    print("=" * 80)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python example_usage.py <repository_path>")
        print("\nExample:")
        print("  python example_usage.py /path/to/your/repo")
        print("  python example_usage.py C:\\Users\\YourName\\Projects\\my-repo")
        sys.exit(1)
    
    repo_path = sys.argv[1]
    analyze_repository(repo_path)
