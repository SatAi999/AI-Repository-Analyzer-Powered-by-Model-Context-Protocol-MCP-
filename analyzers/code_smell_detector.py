"""
Code Smell Detector
Identifies anti-patterns, bad practices, and code quality issues
"""

import ast
import os
from typing import Dict, List, Any
from dataclasses import dataclass
from pathlib import Path
import re


@dataclass
class CodeSmell:
    """Represents a detected code smell"""
    severity: str  # 'low', 'medium', 'high', 'critical'
    smell_type: str
    file_path: str
    line_number: int
    line_end: int
    description: str
    code_snippet: str
    suggestion: str
    reasoning: str


class CodeSmellDetector:
    """Detects various code smells and anti-patterns"""
    
    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.smells: List[CodeSmell] = []
        
    def analyze(self) -> List[CodeSmell]:
        """Run all code smell detections"""
        self.smells = []
        
        for file_path in self._get_python_files():
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    tree = ast.parse(content, filename=str(file_path))
                    
                self._detect_god_classes(tree, file_path, content)
                self._detect_long_functions(tree, file_path, content)
                self._detect_deep_nesting(tree, file_path, content)
                self._detect_duplicate_code(file_path, content)
                self._detect_poor_naming(tree, file_path, content)
                self._detect_missing_error_handling(tree, file_path, content)
                self._detect_magic_numbers(tree, file_path, content)
                self._detect_commented_code(file_path, content)
                
            except Exception as e:
                print(f"Error analyzing {file_path}: {e}")
                
        return sorted(self.smells, key=lambda x: self._severity_score(x.severity), reverse=True)
    
    def _severity_score(self, severity: str) -> int:
        """Convert severity to numeric score"""
        scores = {'critical': 4, 'high': 3, 'medium': 2, 'low': 1}
        return scores.get(severity, 0)
    
    def _get_python_files(self) -> List[Path]:
        """Get all Python files in repository"""
        python_files = []
        for root, dirs, files in os.walk(self.repo_path):
            # Skip common ignore directories
            dirs[:] = [d for d in dirs if d not in ['venv', 'env', 'node_modules', '.git', '__pycache__', 'dist', 'build']]
            
            for file in files:
                if file.endswith('.py'):
                    python_files.append(Path(root) / file)
        
        return python_files
    
    def _detect_god_classes(self, tree: ast.AST, file_path: Path, content: str):
        """Detect classes with too many methods or responsibilities"""
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                methods = [n for n in node.body if isinstance(n, ast.FunctionDef)]
                attributes = [n for n in node.body if isinstance(n, ast.Assign)]
                
                method_count = len(methods)
                attr_count = len(attributes)
                
                if method_count > 15 or attr_count > 10:
                    lines = content.split('\n')
                    snippet = '\n'.join(lines[node.lineno-1:min(node.lineno+5, len(lines))])
                    
                    self.smells.append(CodeSmell(
                        severity='high',
                        smell_type='God Class',
                        file_path=str(file_path.relative_to(self.repo_path)),
                        line_number=node.lineno,
                        line_end=node.end_lineno or node.lineno,
                        description=f'Class "{node.name}" has {method_count} methods and {attr_count} attributes',
                        code_snippet=snippet,
                        suggestion=f'Break down "{node.name}" into smaller, focused classes following Single Responsibility Principle',
                        reasoning='God classes violate SRP, are hard to maintain, test, and understand. Split into focused classes with clear responsibilities.'
                    ))
    
    def _detect_long_functions(self, tree: ast.AST, file_path: Path, content: str):
        """Detect functions that are too long"""
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if node.end_lineno and node.lineno:
                    length = node.end_lineno - node.lineno
                    
                    if length > 50:
                        lines = content.split('\n')
                        snippet = '\n'.join(lines[node.lineno-1:min(node.lineno+5, len(lines))])
                        
                        severity = 'high' if length > 100 else 'medium'
                        
                        self.smells.append(CodeSmell(
                            severity=severity,
                            smell_type='Long Function',
                            file_path=str(file_path.relative_to(self.repo_path)),
                            line_number=node.lineno,
                            line_end=node.end_lineno,
                            description=f'Function "{node.name}" is {length} lines long',
                            code_snippet=snippet,
                            suggestion=f'Extract smaller functions from "{node.name}". Each function should do one thing well.',
                            reasoning='Long functions are hard to understand, test, and maintain. Break into smaller, focused functions with clear names.'
                        ))
    
    def _detect_deep_nesting(self, tree: ast.AST, file_path: Path, content: str):
        """Detect deeply nested code structures"""
        def get_nesting_depth(node, depth=0):
            max_depth = depth
            for child in ast.walk(node):
                if isinstance(child, (ast.If, ast.For, ast.While, ast.With)):
                    child_depth = get_nesting_depth(child, depth + 1)
                    max_depth = max(max_depth, child_depth)
            return max_depth
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                depth = get_nesting_depth(node)
                
                if depth > 4:
                    lines = content.split('\n')
                    snippet = '\n'.join(lines[node.lineno-1:min(node.lineno+5, len(lines))])
                    
                    self.smells.append(CodeSmell(
                        severity='medium',
                        smell_type='Deep Nesting',
                        file_path=str(file_path.relative_to(self.repo_path)),
                        line_number=node.lineno,
                        line_end=node.end_lineno or node.lineno,
                        description=f'Function "{node.name}" has nesting depth of {depth}',
                        code_snippet=snippet,
                        suggestion='Use early returns, guard clauses, or extract nested logic into separate functions',
                        reasoning='Deep nesting reduces readability and increases cognitive load. Flatten structure using early returns and extraction.'
                    ))
    
    def _detect_duplicate_code(self, file_path: Path, content: str):
        """Detect potential duplicate code blocks"""
        lines = content.split('\n')
        line_hashes = {}
        
        # Simple duplicate detection based on line similarity
        for i, line in enumerate(lines):
            stripped = line.strip()
            if len(stripped) > 20 and not stripped.startswith('#'):
                if stripped in line_hashes:
                    line_hashes[stripped].append(i + 1)
                else:
                    line_hashes[stripped] = [i + 1]
        
        for line_text, occurrences in line_hashes.items():
            if len(occurrences) > 3:
                self.smells.append(CodeSmell(
                    severity='medium',
                    smell_type='Duplicate Code',
                    file_path=str(file_path.relative_to(self.repo_path)),
                    line_number=occurrences[0],
                    line_end=occurrences[0],
                    description=f'Similar code appears {len(occurrences)} times',
                    code_snippet=line_text[:100],
                    suggestion='Extract repeated code into a reusable function or method',
                    reasoning='Duplicate code leads to maintenance issues. Changes must be applied in multiple places, increasing bug risk.'
                ))
                break  # Only report once per file
    
    def _detect_poor_naming(self, tree: ast.AST, file_path: Path, content: str):
        """Detect poor naming conventions"""
        poor_names = []
        
        for node in ast.walk(tree):
            name = None
            node_type = None
            
            if isinstance(node, ast.FunctionDef):
                name = node.name
                node_type = 'function'
            elif isinstance(node, ast.ClassDef):
                name = node.name
                node_type = 'class'
            elif isinstance(node, ast.Name):
                name = node.id
                node_type = 'variable'
            
            if name and node_type:
                # Check for single letter names (except common ones like i, x, y)
                if len(name) == 1 and name not in ['i', 'j', 'k', 'x', 'y', 'z']:
                    poor_names.append((name, node.lineno, node_type, 'single-letter'))
                
                # Check for non-descriptive names
                elif name.lower() in ['temp', 'tmp', 'data', 'value', 'val', 'result', 'res', 'foo', 'bar', 'test']:
                    poor_names.append((name, node.lineno, node_type, 'non-descriptive'))
        
        if poor_names:
            name, line_no, node_type, issue = poor_names[0]
            lines = content.split('\n')
            snippet = lines[line_no-1] if line_no <= len(lines) else ''
            
            self.smells.append(CodeSmell(
                severity='low',
                smell_type='Poor Naming',
                file_path=str(file_path.relative_to(self.repo_path)),
                line_number=line_no,
                line_end=line_no,
                description=f'Found {len(poor_names)} poorly named {node_type}s (e.g., "{name}")',
                code_snippet=snippet,
                suggestion='Use descriptive, meaningful names that explain purpose and intent',
                reasoning='Poor names reduce code readability. Names should be self-documenting and reveal intent without needing comments.'
            ))
    
    def _detect_missing_error_handling(self, tree: ast.AST, file_path: Path, content: str):
        """Detect functions that might need error handling"""
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                has_try = any(isinstance(n, ast.Try) for n in ast.walk(node))
                has_risky_ops = any(isinstance(n, (ast.Call, ast.Subscript, ast.Attribute)) for n in ast.walk(node))
                
                if has_risky_ops and not has_try and len(list(ast.walk(node))) > 10:
                    lines = content.split('\n')
                    snippet = '\n'.join(lines[node.lineno-1:min(node.lineno+5, len(lines))])
                    
                    self.smells.append(CodeSmell(
                        severity='medium',
                        smell_type='Missing Error Handling',
                        file_path=str(file_path.relative_to(self.repo_path)),
                        line_number=node.lineno,
                        line_end=node.end_lineno or node.lineno,
                        description=f'Function "{node.name}" lacks error handling',
                        code_snippet=snippet,
                        suggestion='Add try-except blocks for operations that might fail (file I/O, network calls, parsing)',
                        reasoning='Unhandled errors lead to crashes. Add appropriate error handling to make code robust and provide useful error messages.'
                    ))
    
    def _detect_magic_numbers(self, tree: ast.AST, file_path: Path, content: str):
        """Detect magic numbers that should be constants"""
        magic_numbers = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Num):
                # Ignore common numbers like 0, 1, 2, -1
                if node.n not in [0, 1, 2, -1, 0.0, 1.0]:
                    magic_numbers.append((node.n, node.lineno))
        
        if len(magic_numbers) > 3:
            num, line_no = magic_numbers[0]
            lines = content.split('\n')
            snippet = lines[line_no-1] if line_no <= len(lines) else ''
            
            self.smells.append(CodeSmell(
                severity='low',
                smell_type='Magic Numbers',
                file_path=str(file_path.relative_to(self.repo_path)),
                line_number=line_no,
                line_end=line_no,
                description=f'Found {len(magic_numbers)} magic numbers in code',
                code_snippet=snippet,
                suggestion='Extract magic numbers into named constants with meaningful names',
                reasoning='Magic numbers obscure meaning. Use named constants to make code self-documenting and easier to maintain.'
            ))
    
    def _detect_commented_code(self, file_path: Path, content: str):
        """Detect commented-out code blocks"""
        lines = content.split('\n')
        commented_blocks = 0
        
        for i, line in enumerate(lines):
            stripped = line.strip()
            # Look for commented code patterns
            if stripped.startswith('#') and any(pattern in stripped for pattern in ['def ', 'class ', 'import ', 'if ', 'for ', 'while ', '=']):
                commented_blocks += 1
        
        if commented_blocks > 5:
            self.smells.append(CodeSmell(
                severity='low',
                smell_type='Commented Code',
                file_path=str(file_path.relative_to(self.repo_path)),
                line_number=1,
                line_end=len(lines),
                description=f'Found approximately {commented_blocks} lines of commented code',
                code_snippet='# Multiple commented code blocks detected...',
                suggestion='Remove commented code. Use version control (git) to track old code instead',
                reasoning='Commented code creates clutter and confusion. Git history preserves old code, so delete commented blocks.'
            ))
