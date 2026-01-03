"""
Security Analyzer
Detects security vulnerabilities and risks
"""

import ast
import re
from pathlib import Path
from typing import List, Dict, Any
from dataclasses import dataclass


@dataclass
class SecurityIssue:
    """Represents a security issue"""
    severity: str  # 'critical', 'high', 'medium', 'low'
    issue_type: str
    file_path: str
    line_number: int
    description: str
    code_snippet: str
    recommendation: str
    cwe_id: str = None  # Common Weakness Enumeration ID


class SecurityAnalyzer:
    """Analyzes code for security vulnerabilities"""
    
    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.issues: List[SecurityIssue] = []
        
    def analyze(self) -> List[SecurityIssue]:
        """Run security analysis"""
        self.issues = []
        
        for file_path in self._get_python_files():
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self._detect_hardcoded_secrets(file_path, content)
                self._detect_sql_injection(file_path, content)
                self._detect_unsafe_eval(file_path, content)
                self._detect_unsafe_deserialization(file_path, content)
                self._detect_path_traversal(file_path, content)
                self._detect_weak_crypto(file_path, content)
                self._detect_unsafe_file_operations(file_path, content)
                self._detect_command_injection(file_path, content)
                
            except Exception as e:
                print(f"Error analyzing {file_path}: {e}")
        
        return sorted(self.issues, key=lambda x: self._severity_score(x.severity), reverse=True)
    
    def _severity_score(self, severity: str) -> int:
        """Convert severity to numeric score"""
        scores = {'critical': 4, 'high': 3, 'medium': 2, 'low': 1}
        return scores.get(severity, 0)
    
    def _get_python_files(self) -> List[Path]:
        """Get all Python files"""
        python_files = []
        ignore_dirs = {'venv', 'env', 'node_modules', '.git', '__pycache__'}
        
        for root, dirs, files in os.walk(self.repo_path):
            dirs[:] = [d for d in dirs if d not in ignore_dirs]
            for file in files:
                if file.endswith('.py'):
                    python_files.append(Path(root) / file)
        
        return python_files
    
    def _detect_hardcoded_secrets(self, file_path: Path, content: str):
        """Detect hardcoded passwords, API keys, tokens"""
        lines = content.split('\n')
        
        # Patterns for secrets
        patterns = [
            (r'password\s*=\s*["\'](?!.*\{.*\})([^"\']+)["\']', 'Hardcoded Password'),
            (r'api[_-]?key\s*=\s*["\'](?!.*\{.*\})([^"\']+)["\']', 'Hardcoded API Key'),
            (r'secret[_-]?key\s*=\s*["\'](?!.*\{.*\})([^"\']+)["\']', 'Hardcoded Secret Key'),
            (r'token\s*=\s*["\'](?!.*\{.*\})([^"\']+)["\']', 'Hardcoded Token'),
            (r'aws[_-]?secret\s*=\s*["\']([^"\']+)["\']', 'AWS Secret'),
        ]
        
        for i, line in enumerate(lines):
            for pattern, issue_type in patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    # Avoid false positives (env vars, placeholders)
                    if any(placeholder in line.lower() for placeholder in ['your_', 'example', 'placeholder', 'env.get', 'os.environ']):
                        continue
                    
                    self.issues.append(SecurityIssue(
                        severity='critical',
                        issue_type=issue_type,
                        file_path=str(file_path.relative_to(self.repo_path)),
                        line_number=i + 1,
                        description=f'{issue_type} found in source code',
                        code_snippet=line.strip(),
                        recommendation='Move secrets to environment variables or a secure vault (e.g., AWS Secrets Manager, Azure Key Vault)',
                        cwe_id='CWE-798'
                    ))
    
    def _detect_sql_injection(self, file_path: Path, content: str):
        """Detect potential SQL injection vulnerabilities"""
        lines = content.split('\n')
        
        # Look for string formatting in SQL queries
        sql_patterns = [
            r'execute\s*\(\s*["\'].*%s.*["\']',
            r'execute\s*\(\s*f["\']',
            r'cursor\.execute\s*\(\s*.*\+.*\)',
            r'\.execute\s*\(\s*["\'].*\{\}.*["\']',
        ]
        
        for i, line in enumerate(lines):
            for pattern in sql_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    if 'select' in line.lower() or 'insert' in line.lower() or 'update' in line.lower():
                        self.issues.append(SecurityIssue(
                            severity='critical',
                            issue_type='SQL Injection Risk',
                            file_path=str(file_path.relative_to(self.repo_path)),
                            line_number=i + 1,
                            description='SQL query uses string formatting/concatenation',
                            code_snippet=line.strip(),
                            recommendation='Use parameterized queries or prepared statements instead of string formatting',
                            cwe_id='CWE-89'
                        ))
    
    def _detect_unsafe_eval(self, file_path: Path, content: str):
        """Detect use of eval() and exec()"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            if re.search(r'\beval\s*\(', line) or re.search(r'\bexec\s*\(', line):
                self.issues.append(SecurityIssue(
                    severity='high',
                    issue_type='Unsafe Code Execution',
                    file_path=str(file_path.relative_to(self.repo_path)),
                    line_number=i + 1,
                    description='Use of eval() or exec() detected - allows arbitrary code execution',
                    code_snippet=line.strip(),
                    recommendation='Avoid eval()/exec(). Use safer alternatives like ast.literal_eval() for data parsing',
                    cwe_id='CWE-95'
                ))
    
    def _detect_unsafe_deserialization(self, file_path: Path, content: str):
        """Detect unsafe pickle usage"""
        lines = content.split('\n')
        
        if 'import pickle' in content or 'from pickle import' in content:
            for i, line in enumerate(lines):
                if 'pickle.load' in line or 'pickle.loads' in line:
                    self.issues.append(SecurityIssue(
                        severity='high',
                        issue_type='Unsafe Deserialization',
                        file_path=str(file_path.relative_to(self.repo_path)),
                        line_number=i + 1,
                        description='Pickle deserialization can execute arbitrary code',
                        code_snippet=line.strip(),
                        recommendation='Use JSON for data serialization or validate pickle source. Never unpickle untrusted data',
                        cwe_id='CWE-502'
                    ))
    
    def _detect_path_traversal(self, file_path: Path, content: str):
        """Detect path traversal vulnerabilities"""
        lines = content.split('\n')
        
        patterns = [
            r'open\s*\(\s*.*\+',
            r'open\s*\(\s*f["\']',
            r'Path\s*\(\s*.*\+',
        ]
        
        for i, line in enumerate(lines):
            for pattern in patterns:
                if re.search(pattern, line):
                    # Check if there's any user input variable
                    if any(var in line for var in ['request', 'input', 'user', 'param']):
                        self.issues.append(SecurityIssue(
                            severity='high',
                            issue_type='Path Traversal Risk',
                            file_path=str(file_path.relative_to(self.repo_path)),
                            line_number=i + 1,
                            description='File path constructed from user input without validation',
                            code_snippet=line.strip(),
                            recommendation='Validate and sanitize file paths. Use os.path.abspath() and check against allowed directories',
                            cwe_id='CWE-22'
                        ))
    
    def _detect_weak_crypto(self, file_path: Path, content: str):
        """Detect weak cryptographic practices"""
        lines = content.split('\n')
        
        weak_algorithms = ['md5', 'sha1', 'des', 'rc4']
        
        for i, line in enumerate(lines):
            for algo in weak_algorithms:
                if re.search(rf'\b{algo}\b', line, re.IGNORECASE):
                    self.issues.append(SecurityIssue(
                        severity='medium',
                        issue_type='Weak Cryptography',
                        file_path=str(file_path.relative_to(self.repo_path)),
                        line_number=i + 1,
                        description=f'Use of weak cryptographic algorithm: {algo.upper()}',
                        code_snippet=line.strip(),
                        recommendation=f'Use SHA-256 or stronger algorithms. Avoid {algo.upper()} for security-critical operations',
                        cwe_id='CWE-327'
                    ))
    
    def _detect_unsafe_file_operations(self, file_path: Path, content: str):
        """Detect unsafe file operations"""
        lines = content.split('\n')
        
        # Check for files opened without explicit encoding
        for i, line in enumerate(lines):
            if 'open(' in line and 'encoding=' not in line and 'rb' not in line and 'wb' not in line:
                self.issues.append(SecurityIssue(
                    severity='low',
                    issue_type='Missing Encoding',
                    file_path=str(file_path.relative_to(self.repo_path)),
                    line_number=i + 1,
                    description='File opened without explicit encoding',
                    code_snippet=line.strip(),
                    recommendation='Always specify encoding when opening text files: open(file, encoding="utf-8")',
                    cwe_id='CWE-116'
                ))
    
    def _detect_command_injection(self, file_path: Path, content: str):
        """Detect command injection vulnerabilities"""
        lines = content.split('\n')
        
        patterns = [
            r'os\.system\s*\(',
            r'subprocess\.call\s*\(',
            r'subprocess\.run\s*\(',
            r'eval\s*\(',
        ]
        
        for i, line in enumerate(lines):
            for pattern in patterns:
                if re.search(pattern, line):
                    # Check for shell=True or string concatenation
                    if 'shell=True' in line or '+' in line or 'f"' in line or "f'" in line:
                        self.issues.append(SecurityIssue(
                            severity='critical',
                            issue_type='Command Injection Risk',
                            file_path=str(file_path.relative_to(self.repo_path)),
                            line_number=i + 1,
                            description='Command execution with potential user input',
                            code_snippet=line.strip(),
                            recommendation='Use subprocess with list arguments and shell=False. Never use shell=True with user input',
                            cwe_id='CWE-78'
                        ))


import os
