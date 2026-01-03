"""
MCP Server for AI Repository Analyzer
Exposes tools for LLM to analyze GitHub repositories
"""

import os
import sys
import json
import asyncio
from pathlib import Path
from typing import Any, Dict, List
from mcp.server import Server
from mcp.types import Tool, TextContent
import mcp.server.stdio

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from analyzers.code_smell_detector import CodeSmellDetector
from analyzers.architecture_analyzer import ArchitectureAnalyzer
from analyzers.security_analyzer import SecurityAnalyzer


class RepoAnalyzerMCPServer:
    """MCP Server for repository analysis"""
    
    def __init__(self):
        self.server = Server("repo-analyzer")
        self.repo_path = None
        self.setup_handlers()
        
    def setup_handlers(self):
        """Setup MCP tool handlers"""
        
        @self.server.list_tools()
        async def list_tools() -> list[Tool]:
            """List available analysis tools"""
            return [
                Tool(
                    name="set_repository",
                    description="Set the path to the repository to analyze",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "path": {
                                "type": "string",
                                "description": "Absolute path to the repository"
                            }
                        },
                        "required": ["path"]
                    }
                ),
                Tool(
                    name="read_file",
                    description="Read contents of a specific file in the repository",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "file_path": {
                                "type": "string",
                                "description": "Relative path to file from repository root"
                            }
                        },
                        "required": ["file_path"]
                    }
                ),
                Tool(
                    name="list_directory",
                    description="List contents of a directory in the repository",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "dir_path": {
                                "type": "string",
                                "description": "Relative path to directory (empty for root)",
                                "default": ""
                            }
                        }
                    }
                ),
                Tool(
                    name="search_code",
                    description="Search for patterns across the repository",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "pattern": {
                                "type": "string",
                                "description": "Search pattern (supports regex)"
                            },
                            "file_extension": {
                                "type": "string",
                                "description": "Filter by file extension (e.g., '.py')",
                                "default": ""
                            }
                        },
                        "required": ["pattern"]
                    }
                ),
                Tool(
                    name="analyze_architecture",
                    description="Analyze repository architecture, design patterns, and structure",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="detect_code_smells",
                    description="Detect code smells, anti-patterns, and quality issues",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="analyze_security",
                    description="Analyze code for security vulnerabilities and risks",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="get_full_analysis",
                    description="Get complete analysis: architecture, code smells, and security",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="summarize_directory",
                    description="Get high-level summary of a directory's purpose and contents",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "dir_path": {
                                "type": "string",
                                "description": "Relative path to directory",
                                "default": ""
                            }
                        }
                    }
                ),
            ]
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Any) -> list[TextContent]:
            """Handle tool calls"""
            
            try:
                if name == "set_repository":
                    return await self.set_repository(arguments["path"])
                
                # All other tools require repository to be set
                if not self.repo_path:
                    return [TextContent(
                        type="text",
                        text="Error: No repository set. Use set_repository first."
                    )]
                
                if name == "read_file":
                    return await self.read_file(arguments["file_path"])
                elif name == "list_directory":
                    return await self.list_directory(arguments.get("dir_path", ""))
                elif name == "search_code":
                    return await self.search_code(
                        arguments["pattern"],
                        arguments.get("file_extension", "")
                    )
                elif name == "analyze_architecture":
                    return await self.analyze_architecture()
                elif name == "detect_code_smells":
                    return await self.detect_code_smells()
                elif name == "analyze_security":
                    return await self.analyze_security()
                elif name == "get_full_analysis":
                    return await self.get_full_analysis()
                elif name == "summarize_directory":
                    return await self.summarize_directory(arguments.get("dir_path", ""))
                else:
                    return [TextContent(
                        type="text",
                        text=f"Unknown tool: {name}"
                    )]
                    
            except Exception as e:
                return [TextContent(
                    type="text",
                    text=f"Error executing {name}: {str(e)}"
                )]
    
    async def set_repository(self, path: str) -> list[TextContent]:
        """Set repository path"""
        repo_path = Path(path)
        
        if not repo_path.exists():
            return [TextContent(
                type="text",
                text=f"Error: Path does not exist: {path}"
            )]
        
        if not repo_path.is_dir():
            return [TextContent(
                type="text",
                text=f"Error: Path is not a directory: {path}"
            )]
        
        self.repo_path = repo_path
        
        return [TextContent(
            type="text",
            text=f"✓ Repository set to: {path}\n\nYou can now use other tools to analyze this repository."
        )]
    
    async def read_file(self, file_path: str) -> list[TextContent]:
        """Read file contents"""
        full_path = self.repo_path / file_path
        
        if not full_path.exists():
            return [TextContent(
                type="text",
                text=f"Error: File not found: {file_path}"
            )]
        
        try:
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return [TextContent(
                type="text",
                text=f"File: {file_path}\n\n{content}"
            )]
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"Error reading file: {str(e)}"
            )]
    
    async def list_directory(self, dir_path: str) -> list[TextContent]:
        """List directory contents"""
        full_path = self.repo_path / dir_path if dir_path else self.repo_path
        
        if not full_path.exists():
            return [TextContent(
                type="text",
                text=f"Error: Directory not found: {dir_path}"
            )]
        
        try:
            items = sorted(full_path.iterdir(), key=lambda x: (not x.is_dir(), x.name))
            
            result = f"Contents of: {dir_path or '(root)'}\n\n"
            
            dirs = [item for item in items if item.is_dir() and not item.name.startswith('.')]
            files = [item for item in items if item.is_file() and not item.name.startswith('.')]
            
            if dirs:
                result += "📁 Directories:\n"
                for item in dirs:
                    result += f"  - {item.name}/\n"
            
            if files:
                result += "\n📄 Files:\n"
                for item in files:
                    size = item.stat().st_size
                    result += f"  - {item.name} ({size:,} bytes)\n"
            
            return [TextContent(type="text", text=result)]
            
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"Error listing directory: {str(e)}"
            )]
    
    async def search_code(self, pattern: str, file_extension: str) -> list[TextContent]:
        """Search for pattern in code"""
        import re
        
        results = []
        search_pattern = re.compile(pattern, re.IGNORECASE)
        
        for root, dirs, files in os.walk(self.repo_path):
            # Skip common directories
            dirs[:] = [d for d in dirs if d not in ['venv', 'env', 'node_modules', '.git', '__pycache__']]
            
            for file in files:
                if file_extension and not file.endswith(file_extension):
                    continue
                
                file_path = Path(root) / file
                rel_path = file_path.relative_to(self.repo_path)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        for line_num, line in enumerate(f, 1):
                            if search_pattern.search(line):
                                results.append({
                                    'file': str(rel_path),
                                    'line': line_num,
                                    'content': line.strip()
                                })
                                
                                if len(results) >= 50:  # Limit results
                                    break
                except:
                    pass
        
        if not results:
            return [TextContent(
                type="text",
                text=f"No matches found for pattern: {pattern}"
            )]
        
        result_text = f"Found {len(results)} matches for '{pattern}':\n\n"
        for r in results[:20]:  # Show first 20
            result_text += f"{r['file']}:{r['line']}\n  {r['content']}\n\n"
        
        if len(results) > 20:
            result_text += f"... and {len(results) - 20} more matches"
        
        return [TextContent(type="text", text=result_text)]
    
    async def analyze_architecture(self) -> list[TextContent]:
        """Analyze repository architecture"""
        analyzer = ArchitectureAnalyzer(str(self.repo_path))
        result = analyzer.analyze()
        
        # Format the results nicely
        output = "# 🏗️ Architecture Analysis\n\n"
        
        output += f"## Project Type\n{result['project_type']}\n\n"
        
        output += f"## Architectural Style\n"
        output += f"**Style:** {result['architectural_style']['style']}\n"
        output += f"**Description:** {result['architectural_style']['description']}\n"
        
        if result['architectural_style']['characteristics']:
            output += "\n**Characteristics:**\n"
            for char in result['architectural_style']['characteristics']:
                output += f"  - {char}\n"
        
        if result['design_patterns']:
            output += "\n## Design Patterns Detected\n"
            for pattern in result['design_patterns']:
                output += f"\n### {pattern['pattern']}\n"
                output += f"**Confidence:** {pattern['confidence']}\n"
                output += f"**Evidence:** {pattern['evidence']}\n"
                output += f"**Description:** {pattern['description']}\n"
        
        if result['entry_points']:
            output += "\n## Entry Points\n"
            for ep in result['entry_points']:
                output += f"  - **{ep['file']}** - {ep['description']}\n"
        
        output += f"\n## Metrics\n"
        metrics = result['metrics']
        output += f"  - Files: {metrics['total_files']}\n"
        output += f"  - Lines of Code: {metrics['total_lines']:,}\n"
        output += f"  - Classes: {metrics['total_classes']}\n"
        output += f"  - Functions: {metrics['total_functions']}\n"
        output += f"  - Avg Lines/File: {metrics['avg_lines_per_file']}\n"
        
        if result['dependencies']['external_packages']:
            output += f"\n## External Dependencies\n"
            output += f"**Total Packages:** {result['dependencies']['package_count']}\n\n"
            output += "**Key Packages:**\n"
            for pkg in result['dependencies']['external_packages'][:15]:
                output += f"  - {pkg}\n"
        
        return [TextContent(type="text", text=output)]
    
    async def detect_code_smells(self) -> list[TextContent]:
        """Detect code smells"""
        detector = CodeSmellDetector(str(self.repo_path))
        smells = detector.analyze()
        
        if not smells:
            return [TextContent(
                type="text",
                text="✨ No significant code smells detected! Code quality looks good."
            )]
        
        output = f"# 🔍 Code Smells Analysis\n\n"
        output += f"**Total Issues Found:** {len(smells)}\n\n"
        
        # Group by severity
        by_severity = {}
        for smell in smells:
            by_severity.setdefault(smell.severity, []).append(smell)
        
        for severity in ['critical', 'high', 'medium', 'low']:
            if severity in by_severity:
                issues = by_severity[severity]
                output += f"## {severity.upper()} Priority ({len(issues)} issues)\n\n"
                
                for smell in issues[:10]:  # Show top 10 per severity
                    output += f"### {smell.smell_type}\n"
                    output += f"**File:** {smell.file_path}:{smell.line_number}\n"
                    output += f"**Issue:** {smell.description}\n"
                    output += f"**Suggestion:** {smell.suggestion}\n"
                    output += f"**Why it matters:** {smell.reasoning}\n\n"
                    if smell.code_snippet:
                        output += f"```python\n{smell.code_snippet}\n```\n\n"
        
        return [TextContent(type="text", text=output)]
    
    async def analyze_security(self) -> list[TextContent]:
        """Analyze security"""
        analyzer = SecurityAnalyzer(str(self.repo_path))
        issues = analyzer.analyze()
        
        if not issues:
            return [TextContent(
                type="text",
                text="✅ No security issues detected! Code appears secure."
            )]
        
        output = f"# 🔒 Security Analysis\n\n"
        output += f"**Total Security Issues:** {len(issues)}\n\n"
        
        # Group by severity
        by_severity = {}
        for issue in issues:
            by_severity.setdefault(issue.severity, []).append(issue)
        
        for severity in ['critical', 'high', 'medium', 'low']:
            if severity in by_severity:
                sec_issues = by_severity[severity]
                output += f"## {severity.upper()} Risk ({len(sec_issues)} issues)\n\n"
                
                for issue in sec_issues:
                    output += f"### {issue.issue_type}\n"
                    output += f"**File:** {issue.file_path}:{issue.line_number}\n"
                    output += f"**Description:** {issue.description}\n"
                    output += f"**Recommendation:** {issue.recommendation}\n"
                    if issue.cwe_id:
                        output += f"**CWE ID:** {issue.cwe_id}\n"
                    output += f"\n```python\n{issue.code_snippet}\n```\n\n"
        
        return [TextContent(type="text", text=output)]
    
    async def get_full_analysis(self) -> list[TextContent]:
        """Get complete analysis"""
        output = "# 📊 Complete Repository Analysis\n\n"
        
        # Architecture
        arch_result = await self.analyze_architecture()
        output += arch_result[0].text + "\n\n---\n\n"
        
        # Code Smells
        smells_result = await self.detect_code_smells()
        output += smells_result[0].text + "\n\n---\n\n"
        
        # Security
        security_result = await self.analyze_security()
        output += security_result[0].text + "\n\n"
        
        return [TextContent(type="text", text=output)]
    
    async def summarize_directory(self, dir_path: str) -> list[TextContent]:
        """Summarize directory"""
        full_path = self.repo_path / dir_path if dir_path else self.repo_path
        
        if not full_path.exists():
            return [TextContent(
                type="text",
                text=f"Error: Directory not found: {dir_path}"
            )]
        
        analyzer = ArchitectureAnalyzer(str(self.repo_path))
        
        # Get directory info
        if dir_path:
            dir_info = analyzer._analyze_subdirectory(full_path)
        else:
            dir_info = analyzer._analyze_directory_structure()
        
        output = f"# Directory Summary: {dir_path or '(root)'}\n\n"
        output += f"**Purpose:** {dir_info.get('purpose', 'Unknown')}\n"
        output += f"**File Count:** {dir_info.get('file_count', 0)}\n\n"
        
        if 'children' in dir_info:
            output += "## Contents:\n"
            for child in dir_info['children'][:20]:
                if child['type'] == 'directory':
                    output += f"  📁 {child['name']}/  - {child.get('purpose', '')}\n"
                else:
                    output += f"  📄 {child['name']}\n"
        
        return [TextContent(type="text", text=output)]
    
    async def run(self):
        """Run the MCP server"""
        async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options()
            )


async def main():
    """Main entry point"""
    server = RepoAnalyzerMCPServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())
