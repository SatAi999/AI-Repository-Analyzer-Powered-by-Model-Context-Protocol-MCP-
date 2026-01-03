"""
Premium Streamlit UI for AI Repository Analyzer
Dark theme, modern design, developer-focused
"""

import streamlit as st
import os
import sys
from pathlib import Path
import json
import time
from datetime import datetime
import re
import git

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from analyzers.code_smell_detector import CodeSmellDetector
from analyzers.architecture_analyzer import ArchitectureAnalyzer
from analyzers.security_analyzer import SecurityAnalyzer


# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="AI Repository Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================================
# CUSTOM CSS - PREMIUM DARK THEME
# ============================================================================

def load_custom_css():
    """Load custom CSS for premium dark theme"""
    st.markdown("""
    <style>
    /* Import modern font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Main container */
    .main {
        background: linear-gradient(135deg, #0f1419 0%, #1a1f2e 100%);
        color: #e6edf3;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #161b22 0%, #0d1117 100%);
        border-right: 1px solid #30363d;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #c9d1d9;
    }
    
    /* Headers */
    h1, h2, h3 {
        font-weight: 700;
        letter-spacing: -0.02em;
        color: #f0f6fc;
    }
    
    h1 {
        background: linear-gradient(135deg, #58a6ff 0%, #bc8cff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* Cards */
    .card {
        background: rgba(22, 27, 34, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
        transition: all 0.3s ease;
    }
    
    .card:hover {
        border-color: #58a6ff;
        box-shadow: 0 8px 32px rgba(88, 166, 255, 0.2);
        transform: translateY(-2px);
    }
    
    /* Status badges */
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 600;
        margin: 0.25rem;
    }
    
    .badge-critical {
        background: rgba(248, 81, 73, 0.15);
        color: #f85149;
        border: 1px solid rgba(248, 81, 73, 0.3);
    }
    
    .badge-high {
        background: rgba(255, 139, 0, 0.15);
        color: #ff8b00;
        border: 1px solid rgba(255, 139, 0, 0.3);
    }
    
    .badge-medium {
        background: rgba(219, 170, 48, 0.15);
        color: #dbaa30;
        border: 1px solid rgba(219, 170, 48, 0.3);
    }
    
    .badge-low {
        background: rgba(88, 166, 255, 0.15);
        color: #58a6ff;
        border: 1px solid rgba(88, 166, 255, 0.3);
    }
    
    .badge-success {
        background: rgba(46, 160, 67, 0.15);
        color: #2ea043;
        border: 1px solid rgba(46, 160, 67, 0.3);
    }
    
    /* Metric cards */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #58a6ff;
    }
    
    [data-testid="stMetricLabel"] {
        color: #8b949e;
        font-weight: 500;
    }
    
    /* Code blocks */
    .stCodeBlock {
        background: #161b22 !important;
        border: 1px solid #30363d;
        border-radius: 8px;
    }
    
    code {
        background: rgba(110, 118, 129, 0.2);
        color: #79c0ff;
        padding: 0.2rem 0.4rem;
        border-radius: 4px;
        font-family: 'SF Mono', Monaco, monospace;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #238636 0%, #2ea043 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(46, 160, 67, 0.3);
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #2ea043 0%, #238636 100%);
        box-shadow: 0 6px 16px rgba(46, 160, 67, 0.5);
        transform: translateY(-1px);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(22, 27, 34, 0.4);
        padding: 0.5rem;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        color: #8b949e;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        border: none;
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(88, 166, 255, 0.15);
        color: #58a6ff;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(22, 27, 34, 0.6);
        border: 1px solid #30363d;
        border-radius: 8px;
        color: #e6edf3;
        font-weight: 600;
    }
    
    .streamlit-expanderHeader:hover {
        border-color: #58a6ff;
    }
    
    /* Input fields */
    .stTextInput > div > div > input {
        background: rgba(22, 27, 34, 0.6);
        border: 1px solid #30363d;
        border-radius: 8px;
        color: #e6edf3;
        padding: 0.75rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #58a6ff;
        box-shadow: 0 0 0 3px rgba(88, 166, 255, 0.1);
    }
    
    /* Chat messages */
    .chat-message {
        background: rgba(22, 27, 34, 0.6);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    
    .chat-user {
        border-left: 3px solid #58a6ff;
    }
    
    .chat-assistant {
        border-left: 3px solid #2ea043;
    }
    
    /* Progress bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #58a6ff 0%, #bc8cff 100%);
    }
    
    /* File tree */
    .file-tree {
        font-family: 'SF Mono', Monaco, monospace;
        font-size: 0.9rem;
        color: #c9d1d9;
        line-height: 1.6;
    }
    
    .folder {
        color: #58a6ff;
        font-weight: 600;
    }
    
    .file {
        color: #8b949e;
    }
    
    /* Alert boxes */
    .stAlert {
        border-radius: 8px;
        border-left-width: 4px;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #0d1117;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #30363d;
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #484f58;
    }
    </style>
    """, unsafe_allow_html=True)


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_severity_badge(severity: str) -> str:
    """Get HTML badge for severity level"""
    severity_lower = severity.lower()
    return f'<span class="badge badge-{severity_lower}">{severity.upper()}</span>'


def format_file_tree(structure: dict, indent: int = 0) -> str:
    """Format directory structure as tree"""
    tree = ""
    prefix = "  " * indent
    
    if structure['type'] == 'directory':
        tree += f'{prefix}📁 <span class="folder">{structure["name"]}/</span>\n'
        if 'children' in structure:
            for child in structure['children']:
                tree += format_file_tree(child, indent + 1)
    else:
        tree += f'{prefix}📄 <span class="file">{structure["name"]}</span>\n'
    
    return tree


def show_loading_animation(message: str):
    """Show loading animation"""
    with st.spinner(message):
        time.sleep(0.5)


# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

if 'repo_path' not in st.session_state:
    st.session_state.repo_path = None
if 'analysis_cache' not in st.session_state:
    st.session_state.analysis_cache = {}
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'analyzing' not in st.session_state:
    st.session_state.analyzing = False


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    """Main application"""
    load_custom_css()
    
    # Header
    st.markdown("""
    <div style='text-align: center; padding: 2rem 0;'>
        <h1>🔍 AI Repository Analyzer</h1>
        <p style='font-size: 1.2rem; color: #8b949e; margin-top: -1rem;'>
            Powered by Model Context Protocol (MCP)
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Repository Settings")
        
        # Repository path input
        repo_input = st.text_input(
            "Repository Path or URL",
            value="" if 'input_error' in st.session_state else (st.session_state.repo_path or ""),
            placeholder="GitHub URL or local path (e.g., https://github.com/user/repo)",
            help="GitHub repository URL or absolute path to local repository",
            key="repo_input_field"
        )
        
        if st.button("🔗 Connect Repository", use_container_width=True):
            if 'input_error' in st.session_state:
                del st.session_state.input_error
                
            if repo_input:
                # Check if input is a GitHub URL
                github_pattern = r'https?://github\.com/([\w-]+)/([\w-]+)'
                match = re.match(github_pattern, repo_input.strip())
                
                if match:
                    # It's a GitHub URL - clone it
                    owner, repo_name = match.groups()
                    clone_dir = Path.home() / ".ai-repo-analyzer" / "cloned-repos" / f"{owner}_{repo_name}"
                    
                    with st.spinner(f"🔄 Cloning repository {owner}/{repo_name}..."):
                        try:
                            # Create directory if needed
                            clone_dir.parent.mkdir(parents=True, exist_ok=True)
                            
                            # Remove existing clone if it exists
                            if clone_dir.exists():
                                import shutil
                                shutil.rmtree(clone_dir)
                            
                            # Clone the repository
                            git.Repo.clone_from(repo_input.strip(), str(clone_dir))
                            
                            st.session_state.repo_path = str(clone_dir)
                            st.session_state.analysis_cache = {}
                            st.success(f"✓ Repository cloned and connected: {repo_name}")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Failed to clone repository: {str(e)}")
                else:
                    # It's a local path
                    normalized_path = Path(repo_input).expanduser().resolve()
                    if normalized_path.exists() and normalized_path.is_dir():
                        st.session_state.repo_path = str(normalized_path)
                        st.session_state.analysis_cache = {}
                        st.success(f"✓ Repository connected: {normalized_path.name}")
                        st.rerun()
                    else:
                        st.session_state.input_error = True
                        st.error(f"❌ Path not found: `{repo_input}`\n\nPlease enter a valid local directory path.")
            else:
                st.warning("⚠️ Please enter a repository path or GitHub URL")
        
        if st.session_state.repo_path:
            st.markdown("---")
            st.markdown(f"""
            <div class='card'>
                <div style='font-size: 0.9rem;'>
                    <strong>📂 Connected to:</strong><br>
                    <code>{Path(st.session_state.repo_path).name}</code>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Quick actions
            st.markdown("### 🚀 Quick Actions")
            
            if st.button("🏗️ Analyze Architecture", use_container_width=True):
                st.session_state.active_tab = "architecture"
                
            if st.button("🔍 Find Code Smells", use_container_width=True):
                st.session_state.active_tab = "code_smells"
                
            if st.button("🔒 Security Scan", use_container_width=True):
                st.session_state.active_tab = "security"
            
            if st.button("📊 Full Analysis", use_container_width=True):
                st.session_state.active_tab = "full_analysis"
        
        st.markdown("---")
        st.markdown("""
        <div style='font-size: 0.8rem; color: #6e7681; text-align: center;'>
            <p>Built with Streamlit & MCP</p>
            <p>© 2026 AI Repo Analyzer</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main content area
    if not st.session_state.repo_path:
        show_welcome_screen()
    else:
        show_analysis_interface()


def show_welcome_screen():
    """Show welcome screen when no repository is connected"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class='card' style='text-align: center; padding: 3rem;'>
            <h2>👋 Welcome to AI Repository Analyzer</h2>
            <p style='font-size: 1.1rem; color: #8b949e; margin: 2rem 0;'>
                Your intelligent software architect and code reviewer.
            </p>
            
            <div style='text-align: left; margin: 2rem 0;'>
                <h3>✨ Features:</h3>
                <ul style='color: #c9d1d9; font-size: 1rem; line-height: 2;'>
                    <li>🏗️ <strong>Architecture Analysis</strong> - Understand project structure and design patterns</li>
                    <li>🔍 <strong>Code Smell Detection</strong> - Find anti-patterns and quality issues</li>
                    <li>🔒 <strong>Security Scanning</strong> - Identify vulnerabilities and risks</li>
                    <li>💬 <strong>AI Assistant</strong> - Ask questions about your codebase</li>
                    <li>📊 <strong>Comprehensive Reports</strong> - Get detailed insights and recommendations</li>
                </ul>
            </div>
            
            <p style='font-size: 1rem; color: #58a6ff; margin-top: 2rem;'>
                👈 Connect a repository from the sidebar to get started
            </p>
        </div>
        """, unsafe_allow_html=True)


def show_analysis_interface():
    """Show main analysis interface"""
    tabs = st.tabs(["🏗️ Architecture", "🔍 Code Smells", "🔒 Security", "💬 AI Assistant", "📊 Full Report"])
    
    with tabs[0]:
        show_architecture_tab()
    
    with tabs[1]:
        show_code_smells_tab()
    
    with tabs[2]:
        show_security_tab()
    
    with tabs[3]:
        show_ai_assistant_tab()
    
    with tabs[4]:
        show_full_report_tab()


def show_architecture_tab():
    """Architecture overview tab"""
    st.markdown("## 🏗️ Architecture Overview")
    
    if 'architecture' not in st.session_state.analysis_cache:
        if st.button("▶️ Run Architecture Analysis"):
            with st.spinner("Analyzing architecture..."):
                analyzer = ArchitectureAnalyzer(st.session_state.repo_path)
                st.session_state.analysis_cache['architecture'] = analyzer.analyze()
                st.rerun()
        return
    
    result = st.session_state.analysis_cache['architecture']
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Files", f"{result['metrics']['total_files']:,}")
    with col2:
        st.metric("Lines of Code", f"{result['metrics']['total_lines']:,}")
    with col3:
        st.metric("Classes", result['metrics']['total_classes'])
    with col4:
        st.metric("Functions", result['metrics']['total_functions'])
    
    # Project info
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class='card'>
            <h3>📦 Project Type</h3>
            <p style='font-size: 1.2rem; color: #58a6ff;'>{result['project_type']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class='card'>
            <h3>🏛️ Architectural Style</h3>
            <p style='font-size: 1.2rem; color: #58a6ff;'>{result['architectural_style']['style']}</p>
            <p style='color: #8b949e;'>{result['architectural_style']['description']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Design Patterns
    if result['design_patterns']:
        st.markdown("### 🎨 Design Patterns Detected")
        for pattern in result['design_patterns']:
            with st.expander(f"{pattern['pattern']} - {pattern['confidence']} Confidence"):
                st.markdown(f"**Evidence:** {pattern['evidence']}")
                st.markdown(f"**Description:** {pattern['description']}")
    
    # Directory Structure
    st.markdown("### 📁 Directory Structure")
    tree_html = f"<pre class='file-tree'>{format_file_tree(result['directory_structure'])}</pre>"
    st.markdown(tree_html, unsafe_allow_html=True)
    
    # Entry Points
    if result['entry_points']:
        st.markdown("### 🚪 Entry Points")
        for ep in result['entry_points']:
            st.markdown(f"""
            <div class='card'>
                <strong>📄 {ep['file']}</strong><br>
                <span style='color: #8b949e;'>{ep['description']}</span>
            </div>
            """, unsafe_allow_html=True)


def show_code_smells_tab():
    """Code smells tab"""
    st.markdown("## 🔍 Code Smells Analysis")
    
    if 'code_smells' not in st.session_state.analysis_cache:
        if st.button("▶️ Run Code Smell Detection"):
            with st.spinner("Detecting code smells..."):
                detector = CodeSmellDetector(st.session_state.repo_path)
                st.session_state.analysis_cache['code_smells'] = detector.analyze()
                st.rerun()
        return
    
    smells = st.session_state.analysis_cache['code_smells']
    
    if not smells:
        st.success("✨ No significant code smells detected! Your code quality is excellent.")
        return
    
    # Summary metrics
    severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
    for smell in smells:
        severity_counts[smell.severity] += 1
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-critical' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['critical']}
            </div>
            <p>Critical</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-high' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['high']}
            </div>
            <p>High</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-medium' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['medium']}
            </div>
            <p>Medium</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-low' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['low']}
            </div>
            <p>Low</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Group by severity
    st.markdown("### 🎯 Detected Issues")
    
    for severity in ['critical', 'high', 'medium', 'low']:
        severity_smells = [s for s in smells if s.severity == severity]
        if not severity_smells:
            continue
        
        st.markdown(f"#### {get_severity_badge(severity)} Priority ({len(severity_smells)} issues)", unsafe_allow_html=True)
        
        for smell in severity_smells[:10]:  # Show top 10
            with st.expander(f"{smell.smell_type} - {smell.file_path}:{smell.line_number}"):
                st.markdown(f"**Issue:** {smell.description}")
                st.markdown(f"**Why it matters:** {smell.reasoning}")
                st.markdown(f"**Suggestion:** {smell.suggestion}")
                if smell.code_snippet:
                    st.code(smell.code_snippet, language="python")


def show_security_tab():
    """Security analysis tab"""
    st.markdown("## 🔒 Security Analysis")
    
    if 'security' not in st.session_state.analysis_cache:
        if st.button("▶️ Run Security Scan"):
            with st.spinner("Scanning for security issues..."):
                analyzer = SecurityAnalyzer(st.session_state.repo_path)
                st.session_state.analysis_cache['security'] = analyzer.analyze()
                st.rerun()
        return
    
    issues = st.session_state.analysis_cache['security']
    
    if not issues:
        st.success("✅ No security issues detected! Your code appears secure.")
        return
    
    # Summary
    severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
    for issue in issues:
        severity_counts[issue.severity] += 1
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-critical' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['critical']}
            </div>
            <p>Critical</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-high' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['high']}
            </div>
            <p>High</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-medium' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['medium']}
            </div>
            <p>Medium</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
            <div class='badge badge-low' style='font-size: 1.5rem; padding: 0.5rem 1rem;'>
                {severity_counts['low']}
            </div>
            <p>Low</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Issues
    st.markdown("### 🚨 Security Issues")
    
    for severity in ['critical', 'high', 'medium', 'low']:
        severity_issues = [i for i in issues if i.severity == severity]
        if not severity_issues:
            continue
        
        st.markdown(f"#### {get_severity_badge(severity)} Risk ({len(severity_issues)} issues)", unsafe_allow_html=True)
        
        for issue in severity_issues:
            with st.expander(f"{issue.issue_type} - {issue.file_path}:{issue.line_number}"):
                st.markdown(f"**Description:** {issue.description}")
                st.markdown(f"**Recommendation:** {issue.recommendation}")
                if issue.cwe_id:
                    st.markdown(f"**CWE ID:** {issue.cwe_id}")
                if issue.code_snippet:
                    st.code(issue.code_snippet, language="python")


def show_ai_assistant_tab():
    """AI Assistant chat interface"""
    st.markdown("## 💬 AI Assistant")
    st.markdown("Ask questions about your codebase architecture and quality.")
    
    # Predefined queries
    st.markdown("### 💡 Quick Questions")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🏗️ Explain the architecture"):
            st.session_state.chat_history.append({
                'role': 'user',
                'content': 'Explain the architecture of this repository'
            })
            st.rerun()
        
        if st.button("🔍 Find biggest issues"):
            st.session_state.chat_history.append({
                'role': 'user',
                'content': 'What are the biggest design issues in this project?'
            })
            st.rerun()
    
    with col2:
        if st.button("✨ Suggest improvements"):
            st.session_state.chat_history.append({
                'role': 'user',
                'content': 'How would a senior engineer improve this codebase?'
            })
            st.rerun()
        
        if st.button("📦 Production readiness"):
            st.session_state.chat_history.append({
                'role': 'user',
                'content': 'Is this project production-ready? Why or why not?'
            })
            st.rerun()
    
    # Chat history
    st.markdown("---")
    for msg in st.session_state.chat_history:
        if msg['role'] == 'user':
            st.markdown(f"""
            <div class='chat-message chat-user'>
                <strong>👤 You:</strong><br>
                {msg['content']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='chat-message chat-assistant'>
                <strong>🤖 AI Assistant:</strong><br>
                {msg['content']}
            </div>
            """, unsafe_allow_html=True)
    
    # Note about MCP integration
    st.info("💡 **Note:** Full AI chat integration requires MCP server connection. This demo shows the UI interface.")


def show_full_report_tab():
    """Full comprehensive report"""
    st.markdown("## 📊 Comprehensive Repository Report")
    
    if st.button("▶️ Generate Full Report"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Architecture
        status_text.text("Analyzing architecture...")
        progress_bar.progress(33)
        if 'architecture' not in st.session_state.analysis_cache:
            analyzer = ArchitectureAnalyzer(st.session_state.repo_path)
            st.session_state.analysis_cache['architecture'] = analyzer.analyze()
        
        # Code Smells
        status_text.text("Detecting code smells...")
        progress_bar.progress(66)
        if 'code_smells' not in st.session_state.analysis_cache:
            detector = CodeSmellDetector(st.session_state.repo_path)
            st.session_state.analysis_cache['code_smells'] = detector.analyze()
        
        # Security
        status_text.text("Running security scan...")
        progress_bar.progress(100)
        if 'security' not in st.session_state.analysis_cache:
            sec_analyzer = SecurityAnalyzer(st.session_state.repo_path)
            st.session_state.analysis_cache['security'] = sec_analyzer.analyze()
        
        status_text.text("✓ Analysis complete!")
        time.sleep(0.5)
        progress_bar.empty()
        status_text.empty()
        st.rerun()
    
    # Show all reports
    if all(k in st.session_state.analysis_cache for k in ['architecture', 'code_smells', 'security']):
        arch = st.session_state.analysis_cache['architecture']
        smells = st.session_state.analysis_cache['code_smells']
        security = st.session_state.analysis_cache['security']
        
        # Executive Summary
        st.markdown("### 📋 Executive Summary")
        
        total_issues = len(smells) + len(security)
        critical_issues = len([s for s in smells if s.severity == 'critical']) + len([s for s in security if s.severity == 'critical'])
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Issues", total_issues)
        with col2:
            st.metric("Critical Issues", critical_issues)
        with col3:
            health_score = max(0, 100 - (critical_issues * 20 + total_issues * 2))
            st.metric("Health Score", f"{health_score}%")
        
        # Production Readiness
        st.markdown("### 🎯 Production Readiness Assessment")
        
        if critical_issues == 0 and total_issues < 10:
            st.success("✅ **PRODUCTION READY** - Code quality is excellent with minimal issues.")
        elif critical_issues == 0 and total_issues < 30:
            st.warning("⚠️ **NEEDS IMPROVEMENT** - Address medium/low priority issues before deployment.")
        else:
            st.error("❌ **NOT READY** - Critical issues must be resolved before production deployment.")
        
        # Recommendations
        st.markdown("### 💡 Senior Engineer Recommendations")
        
        recommendations = [
            "✨ **Code Quality**: " + (f"Fix {len(smells)} code smells to improve maintainability" if smells else "Code quality is good"),
            "🔒 **Security**: " + (f"Address {len(security)} security issues immediately" if security else "No security issues detected"),
            f"🏗️ **Architecture**: Current style: {arch['architectural_style']['style']}"
        ]
        
        for rec in recommendations:
            st.markdown(f"""
            <div class='card'>
                {rec}
            </div>
            """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
