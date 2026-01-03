"""
Architecture Analyzer
Detects project structure, design patterns, and architectural styles
"""

import os
import ast
from pathlib import Path
from typing import Dict, List, Any, Set
from dataclasses import dataclass
from collections import defaultdict
import json


@dataclass
class ArchitectureInsight:
    """Represents an architectural finding"""
    category: str
    title: str
    description: str
    details: Dict[str, Any]
    recommendations: List[str]


class ArchitectureAnalyzer:
    """Analyzes repository architecture and design patterns"""
    
    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.insights: List[ArchitectureInsight] = []
        self.structure: Dict[str, Any] = {}
        
    def analyze(self) -> Dict[str, Any]:
        """Perform comprehensive architecture analysis"""
        
        # Analyze directory structure
        self.structure = self._analyze_directory_structure()
        
        # Detect project type
        project_type = self._detect_project_type()
        
        # Detect design patterns
        patterns = self._detect_design_patterns()
        
        # Analyze module relationships
        dependencies = self._analyze_dependencies()
        
        # Detect architectural style
        arch_style = self._detect_architectural_style()
        
        # Identify entry points
        entry_points = self._find_entry_points()
        
        # Calculate metrics
        metrics = self._calculate_metrics()
        
        return {
            'project_type': project_type,
            'architectural_style': arch_style,
            'design_patterns': patterns,
            'directory_structure': self.structure,
            'entry_points': entry_points,
            'dependencies': dependencies,
            'metrics': metrics,
            'insights': [self._insight_to_dict(i) for i in self.insights]
        }
    
    def _analyze_directory_structure(self) -> Dict[str, Any]:
        """Build a tree of the repository structure"""
        structure = {
            'name': self.repo_path.name,
            'type': 'directory',
            'children': [],
            'purpose': 'Root directory'
        }
        
        ignore_dirs = {'venv', 'env', 'node_modules', '.git', '__pycache__', 'dist', 'build', '.next', '.venv'}
        
        for item in sorted(self.repo_path.iterdir()):
            if item.name.startswith('.') and item.name not in ['.github', '.vscode']:
                continue
            if item.name in ignore_dirs:
                continue
                
            if item.is_dir():
                child_info = self._analyze_subdirectory(item)
                structure['children'].append(child_info)
            elif item.is_file():
                structure['children'].append({
                    'name': item.name,
                    'type': 'file',
                    'size': item.stat().st_size
                })
        
        return structure
    
    def _analyze_subdirectory(self, path: Path) -> Dict[str, Any]:
        """Analyze a subdirectory and infer its purpose"""
        dir_info = {
            'name': path.name,
            'type': 'directory',
            'purpose': self._infer_directory_purpose(path),
            'file_count': 0,
            'children': []
        }
        
        ignore_dirs = {'venv', 'env', 'node_modules', '.git', '__pycache__', 'dist', 'build'}
        
        try:
            for item in sorted(path.iterdir()):
                if item.name.startswith('.'):
                    continue
                if item.name in ignore_dirs:
                    continue
                    
                if item.is_file():
                    dir_info['file_count'] += 1
                    if dir_info['file_count'] <= 10:  # Limit children to avoid huge trees
                        dir_info['children'].append({
                            'name': item.name,
                            'type': 'file'
                        })
                elif item.is_dir() and len(dir_info['children']) < 5:
                    dir_info['children'].append({
                        'name': item.name,
                        'type': 'directory',
                        'purpose': self._infer_directory_purpose(item)
                    })
        except PermissionError:
            pass
        
        return dir_info
    
    def _infer_directory_purpose(self, path: Path) -> str:
        """Infer the purpose of a directory based on its name and contents"""
        name = path.name.lower()
        
        purpose_map = {
            'src': 'Source code',
            'app': 'Application code',
            'lib': 'Library code',
            'utils': 'Utility functions',
            'helpers': 'Helper functions',
            'models': 'Data models / ORM',
            'views': 'View layer (MVC)',
            'controllers': 'Controller layer (MVC)',
            'services': 'Business logic services',
            'api': 'API endpoints',
            'routes': 'Routing logic',
            'middleware': 'Middleware components',
            'config': 'Configuration files',
            'tests': 'Test files',
            'test': 'Test files',
            'docs': 'Documentation',
            'static': 'Static assets',
            'public': 'Public assets',
            'templates': 'HTML templates',
            'components': 'UI components',
            'pages': 'Page components',
            'hooks': 'Custom hooks',
            'store': 'State management',
            'reducers': 'Redux reducers',
            'actions': 'Redux actions',
            'database': 'Database related',
            'migrations': 'Database migrations',
            'scripts': 'Utility scripts',
            'bin': 'Executable scripts',
            'core': 'Core functionality',
            'common': 'Shared/common code',
            'shared': 'Shared code',
            'interfaces': 'Interface definitions',
            'types': 'Type definitions',
            'dto': 'Data Transfer Objects',
            'entities': 'Domain entities',
            'repositories': 'Data repositories',
            'adapters': 'Adapter layer',
            'infrastructure': 'Infrastructure layer',
            'domain': 'Domain layer',
            'presentation': 'Presentation layer',
        }
        
        return purpose_map.get(name, 'General purpose directory')
    
    def _detect_project_type(self) -> str:
        """Detect the type of project (web app, library, CLI, etc.)"""
        files = list(self.repo_path.rglob('*'))
        file_names = {f.name for f in files if f.is_file()}
        
        # Check for specific project types
        if 'package.json' in file_names:
            return 'JavaScript/Node.js Project'
        elif 'requirements.txt' in file_names or 'setup.py' in file_names or 'pyproject.toml' in file_names:
            if 'manage.py' in file_names:
                return 'Django Web Application'
            elif any('flask' in f.name.lower() for f in files):
                return 'Flask Web Application'
            elif any('fastapi' in f.name.lower() for f in files):
                return 'FastAPI Application'
            elif 'streamlit' in str(self.repo_path):
                return 'Streamlit Application'
            else:
                return 'Python Project'
        elif 'pom.xml' in file_names or 'build.gradle' in file_names:
            return 'Java Project'
        elif 'Cargo.toml' in file_names:
            return 'Rust Project'
        elif 'go.mod' in file_names:
            return 'Go Project'
        
        return 'Unknown Project Type'
    
    def _detect_design_patterns(self) -> List[Dict[str, str]]:
        """Detect common design patterns in the codebase"""
        patterns = []
        
        # Check directory structure for patterns
        dirs = {d.name.lower() for d in self.repo_path.rglob('*') if d.is_dir()}
        
        # MVC Pattern
        if {'models', 'views', 'controllers'}.issubset(dirs):
            patterns.append({
                'pattern': 'MVC (Model-View-Controller)',
                'confidence': 'High',
                'evidence': 'Dedicated models/, views/, and controllers/ directories',
                'description': 'Separates data (Model), UI (View), and logic (Controller)'
            })
        
        # Repository Pattern
        if 'repositories' in dirs or 'repository' in dirs:
            patterns.append({
                'pattern': 'Repository Pattern',
                'confidence': 'High',
                'evidence': 'Dedicated repositories/ directory',
                'description': 'Abstracts data access logic from business logic'
            })
        
        # Service Layer Pattern
        if 'services' in dirs:
            patterns.append({
                'pattern': 'Service Layer Pattern',
                'confidence': 'High',
                'evidence': 'Dedicated services/ directory',
                'description': 'Encapsulates business logic in service classes'
            })
        
        # Clean Architecture / Layered
        if {'domain', 'infrastructure', 'presentation'}.intersection(dirs):
            patterns.append({
                'pattern': 'Clean Architecture / Layered Architecture',
                'confidence': 'Medium',
                'evidence': 'Layered directory structure detected',
                'description': 'Separates concerns into distinct layers'
            })
        
        # Adapter Pattern
        if 'adapters' in dirs:
            patterns.append({
                'pattern': 'Adapter Pattern',
                'confidence': 'Medium',
                'evidence': 'Dedicated adapters/ directory',
                'description': 'Converts interfaces to work with different systems'
            })
        
        # Factory Pattern (code-level detection)
        python_files = list(self.repo_path.rglob('*.py'))
        for py_file in python_files[:20]:  # Check first 20 files
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    if 'Factory' in content and 'def create' in content:
                        patterns.append({
                            'pattern': 'Factory Pattern',
                            'confidence': 'Medium',
                            'evidence': f'Factory classes found in {py_file.name}',
                            'description': 'Encapsulates object creation logic'
                        })
                        break
            except:
                pass
        
        return patterns
    
    def _detect_architectural_style(self) -> Dict[str, Any]:
        """Detect the overall architectural style"""
        dirs = {d.name.lower() for d in self.repo_path.rglob('*') if d.is_dir()}
        
        # Monolithic vs Microservices
        if 'services' in dirs:
            style = 'Service-Oriented / Microservices-like'
            desc = 'Code is organized into service modules'
        elif {'models', 'views', 'controllers'}.issubset(dirs):
            style = 'Monolithic MVC'
            desc = 'Traditional MVC monolithic architecture'
        elif {'domain', 'infrastructure', 'presentation'}.intersection(dirs):
            style = 'Clean/Hexagonal Architecture'
            desc = 'Layered architecture with clear separation of concerns'
        else:
            style = 'Modular Monolith'
            desc = 'Monolithic application with modular structure'
        
        return {
            'style': style,
            'description': desc,
            'characteristics': self._get_arch_characteristics(dirs)
        }
    
    def _get_arch_characteristics(self, dirs: Set[str]) -> List[str]:
        """Get architectural characteristics"""
        characteristics = []
        
        if 'tests' in dirs or 'test' in dirs:
            characteristics.append('Has test suite')
        if 'api' in dirs:
            characteristics.append('API-driven')
        if 'database' in dirs or 'models' in dirs:
            characteristics.append('Database-backed')
        if 'middleware' in dirs:
            characteristics.append('Uses middleware pattern')
        if 'config' in dirs:
            characteristics.append('Externalized configuration')
        
        return characteristics
    
    def _find_entry_points(self) -> List[Dict[str, str]]:
        """Find application entry points"""
        entry_points = []
        
        # Common entry point files
        entry_files = ['main.py', 'app.py', '__main__.py', 'manage.py', 'run.py', 'server.py', 'index.js', 'main.js']
        
        for entry_file in entry_files:
            matches = list(self.repo_path.rglob(entry_file))
            for match in matches:
                entry_points.append({
                    'file': str(match.relative_to(self.repo_path)),
                    'type': 'Primary entry point',
                    'description': f'Main application entry point: {entry_file}'
                })
        
        # Check for __main__ execution
        for py_file in self.repo_path.rglob('*.py'):
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    if '__name__ == "__main__"' in f.read():
                        entry_points.append({
                            'file': str(py_file.relative_to(self.repo_path)),
                            'type': 'Executable script',
                            'description': 'Contains main execution block'
                        })
            except:
                pass
        
        return entry_points[:10]  # Limit to 10
    
    def _analyze_dependencies(self) -> Dict[str, Any]:
        """Analyze module dependencies and imports"""
        dependencies = {
            'external': set(),
            'internal': defaultdict(set),
            'circular': []
        }
        
        for py_file in self.repo_path.rglob('*.py'):
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    tree = ast.parse(f.read(), filename=str(py_file))
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            dependencies['external'].add(alias.name.split('.')[0])
                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            dependencies['external'].add(node.module.split('.')[0])
            except:
                pass
        
        # Filter out standard library
        stdlib = {'os', 'sys', 'json', 'time', 'datetime', 'collections', 're', 'math', 'random', 'typing', 'pathlib'}
        dependencies['external'] = sorted(list(dependencies['external'] - stdlib))
        
        return {
            'external_packages': dependencies['external'][:20],
            'package_count': len(dependencies['external'])
        }
    
    def _calculate_metrics(self) -> Dict[str, Any]:
        """Calculate various code metrics"""
        python_files = list(self.repo_path.rglob('*.py'))
        
        total_lines = 0
        total_files = len(python_files)
        total_classes = 0
        total_functions = 0
        
        for py_file in python_files:
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    lines = len(content.split('\n'))
                    total_lines += lines
                    
                    tree = ast.parse(content, filename=str(py_file))
                    total_classes += sum(1 for _ in ast.walk(tree) if isinstance(_, ast.ClassDef))
                    total_functions += sum(1 for _ in ast.walk(tree) if isinstance(_, ast.FunctionDef))
            except:
                pass
        
        return {
            'total_files': total_files,
            'total_lines': total_lines,
            'total_classes': total_classes,
            'total_functions': total_functions,
            'avg_lines_per_file': total_lines // total_files if total_files > 0 else 0
        }
    
    def _insight_to_dict(self, insight: ArchitectureInsight) -> Dict[str, Any]:
        """Convert insight to dictionary"""
        return {
            'category': insight.category,
            'title': insight.title,
            'description': insight.description,
            'details': insight.details,
            'recommendations': insight.recommendations
        }
