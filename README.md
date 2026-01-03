AI GitHub Repository Analyzer

Transform any codebase into actionable insights with the power of AI. This intelligent repository analyzer combines advanced static analysis with Llama2 AI to deliver deep understanding of code architecture, quality, and security—all through a beautiful, developer-friendly interface.


What This Tool Does For You

Imagine pointing this tool at any GitHub repository and instantly receiving a comprehensive health report. Whether you're evaluating a potential hire's portfolio, auditing legacy code, planning a refactor, or just curious about how a popular open-source project is built, this analyzer does the heavy lifting.

The tool examines your codebase from three critical angles:

Architecture Analysis reveals the hidden structure of your project. It identifies design patterns like MVC, Singleton, Factory, and Observer automatically. It maps out your directory structure, detects whether you're running Django, Flask, FastAPI, React, or any other framework, and calculates key metrics like lines of code, cyclomatic complexity, and maintainability scores. You get a bird's eye view of how the codebase is organized and whether it follows best practices.

Code Quality Detection acts like a senior developer reviewing your code. It finds god classes that have grown too large, functions that do too much, deeply nested conditionals that hurt readability, duplicated code blocks, poor naming conventions, missing error handling, magic numbers sprinkled throughout, and even commented-out code that should have been deleted. Each issue comes with severity ratings and exact file locations.

Security Scanning identifies vulnerabilities before they become incidents. The analyzer detects hardcoded secrets, SQL injection risks, unsafe eval usage, insecure deserialization, path traversal vulnerabilities, weak cryptography, and command injection points. Every finding includes the CWE identifier and remediation advice.

But here's what makes this different: everything runs locally with Llama2. Your code never leaves your machine. No API costs, no data privacy concerns, unlimited analyses. The AI assistant can answer questions about your codebase in natural language, explain architectural decisions, suggest refactoring strategies, and provide context-aware recommendations.


The Streamlit Interface

The user interface was designed with developers in mind. Dark theme by default because let's be honest, that's how we work. The layout is clean and distraction-free with everything accessible through intuitive tabs.

When you first open the app, you're greeted with a simple input: paste a GitHub URL or enter a local path. That's it. If you provide a GitHub URL, the tool automatically clones the repository for you. No manual setup, no command-line git operations. Just paste and analyze.

The Architecture tab shows you the big picture. Visual charts display your file distribution, design patterns detected, and framework identification. You see exactly which patterns exist in your codebase and where. The directory tree is fully interactive, letting you explore the structure at a glance.

The Code Smells tab breaks down quality issues by severity. Critical issues like god classes are highlighted in red. Major issues like long functions appear in orange. Each smell shows the file path, line numbers, and a clear description of the problem. Filter by severity, search by file name, export the results as JSON for your CI/CD pipeline.

The Security tab takes the same approach but focuses on vulnerabilities. Every issue includes its CWE identifier so you can research the broader context. Severity levels help you prioritize remediation. The export functionality lets you integrate findings into your security workflow.

The AI Assistant tab is where things get interesting. You can ask questions in plain English like "What design patterns are used in this codebase?" or "Are there any security concerns?" or "How is authentication implemented?" The Llama2 model running locally on your machine provides thoughtful, context-aware answers based on the analysis results.

The Full Report tab gives you everything in one comprehensive view. Think of it as the executive summary and detailed findings combined. Perfect for stakeholders who want the complete picture without clicking through tabs.


Installation Is Straightforward

Clone the repository or download it. Install the dependencies with pip install -r requirements.txt. That's the standard stuff. The interesting part is the Llama2 setup.

First, install Ollama from ollama.ai. It's a single download for Windows, Mac, or Linux. Once installed, pull the Llama2 model with ollama pull llama2. If you want better code analysis, use ollama pull codellama instead. The CodeLlama model is specifically trained for programming tasks.

Then install the Python package with pip install ollama. Create your environment file by copying .env.example to .env. The defaults work fine—Ollama runs on localhost:11434 and uses whatever model you pulled.

Test that everything works by running python -c "from llm.llm_factory import test_llm_connection; test_llm_connection()". You should see a success message. If Llama2 responds, you're ready to analyze code.


Running The Application

Start the Streamlit interface with streamlit run app.py. Your browser opens automatically to localhost:8501. The app is responsive and works on any screen size.

In the sidebar, enter a repository path or GitHub URL. For example:

    https://github.com/pallets/flask
    https://github.com/django/django  
    D:\MyProjects\AwesomeApp
    ~/code/some-project

Click Connect Repository. If it's a GitHub URL, you'll see a progress spinner while the repository clones. Local paths connect instantly. Once connected, the repository name appears in the sidebar and all analysis tabs become active.

Navigate to any tab and click Analyze. The tool examines your codebase and displays results within seconds for small projects, or a minute or two for massive repositories. Results are cached, so switching between tabs is instant after the initial analysis.

Ask the AI assistant anything about the code. "Explain the authentication flow" or "What would you refactor first?" or "Is this production-ready?" The responses are contextual because the AI has access to all the analysis results.


Python API For Automation

You don't have to use the UI. The analyzers work as standalone Python modules.

Architecture Analysis:

    from analyzers.architecture_analyzer import ArchitectureAnalyzer

    analyzer = ArchitectureAnalyzer("/path/to/repository")
    results = analyzer.analyze()

    print(f"Project Type: {results['project_type']}")
    print(f"Framework: {results['framework_detection']}")
    print(f"Patterns: {results['design_patterns']}")
    print(f"Lines of Code: {results['metrics']['total_lines']}")

Code Smell Detection:

    from analyzers.code_smell_detector import CodeSmellDetector

    detector = CodeSmellDetector("/path/to/repository")
    smells = detector.detect_all()

    critical = [s for s in smells if s.severity == "critical"]
    print(f"Found {len(critical)} critical issues")

    for smell in critical:
        print(f"{smell.type} in {smell.file_path}:{smell.line_number}")

Security Analysis:

    from analyzers.security_analyzer import SecurityAnalyzer

    analyzer = SecurityAnalyzer("/path/to/repository")
    vulnerabilities = analyzer.analyze()

    for vuln in vulnerabilities:
        print(f"[{vuln.severity}] {vuln.vulnerability_type}")
        print(f"  File: {vuln.file_path}:{vuln.line_number}")
        print(f"  CWE: {vuln.cwe_id}")

Integrate these into your CI/CD pipeline, pre-commit hooks, or automated code reviews. The analyzers are fast enough to run on every commit.


Technical Architecture

The system consists of three independent analyzer modules. Each one focuses on a specific aspect of code quality and can run standalone or together.

The Architecture Analyzer parses Python files using the ast module. It walks the abstract syntax tree to identify classes, functions, imports, and structural patterns. Pattern detection works by matching code structures against known signatures. For example, it identifies the Singleton pattern by looking for classes with __new__ or __init__ methods that enforce single instances. The MVC pattern is detected by examining directory structure combined with code organization.

The Code Smell Detector uses multiple techniques. Complexity analysis with radon calculates cyclomatic complexity for every function. God class detection measures class size by counting methods and lines. Nesting depth is determined by traversing the AST and tracking indentation levels. Duplicate code detection uses a hash-based approach to find similar code blocks. Poor naming is caught with regex patterns that check for single-letter variables, unclear abbreviations, and non-descriptive names.

The Security Analyzer applies pattern matching against known vulnerability signatures. It checks for hardcoded secrets using regex patterns for API keys, passwords, and tokens. SQL injection detection looks for string concatenation in database queries. Command injection scanning identifies subprocess calls with unsanitized input. Each vulnerability type has a dedicated detection method with configurable sensitivity.

The Llama2 integration happens through the LLM Factory. This component abstracts away the details of talking to Ollama. It provides a simple interface where you pass a prompt and get a response. The factory handles connection pooling, error handling, and retries. When you ask the AI assistant a question, the app packages the analysis results with your question and sends it to Llama2. The response comes back as natural language that explains the findings.

The Streamlit UI ties everything together. Session state manages the connected repository and cached analysis results. When you analyze a tab, the UI calls the appropriate analyzer, stores the results in session state, and renders the visualizations. Subsequent visits to that tab load from cache instead of re-analyzing.


MCP Server Integration

The Model Context Protocol server exposes the analyzers as tools that can be called by any MCP-compatible client. Think of it as an API for code analysis.

The server implements nine tools:

set_repository accepts a path and configures the working directory. All subsequent analysis operations use this repository.

read_file returns the contents of any file in the repository. Useful for examining specific files after analysis identifies them as interesting.

list_directory shows the directory contents. Helpful for exploring the repository structure programmatically.

search_code finds text patterns across all files. It's like grep but exposed as an MCP tool.

analyze_architecture runs the full architecture analysis and returns the results as structured JSON.

detect_code_smells executes all smell detection and returns the findings.

analyze_security performs security scanning and returns vulnerabilities.

get_full_analysis runs everything at once and returns comprehensive results. This is what the Full Report tab uses.

summarize_directory generates a text summary of a directory's contents and purpose.

Any MCP client can connect to this server and call these tools. This enables integration with Claude Desktop, VS Code extensions, or custom workflows. The protocol handles request/response serialization, error handling, and streaming for large results.


Configuration Options

The .env file controls behavior. OLLAMA_BASE_URL specifies where Ollama is running. Usually localhost:11434 unless you're running it on a different machine. OLLAMA_MODEL determines which model to use. Options include llama2 for general use, codellama for code-focused tasks, mistral for fast responses, or mixtral for highest quality.

If you want to exclude certain directories from analysis, edit the analyzer initialization:

    analyzer = ArchitectureAnalyzer(
        repo_path="/path/to/repo",
        exclude_patterns=['node_modules', '.git', '__pycache__', 'venv']
    )

The analyzers respect these exclusions and skip those directories entirely.

Sensitivity thresholds can be adjusted. Want to flag functions over 15 lines instead of 50? Modify the threshold in CodeSmellDetector:

    detector = CodeSmellDetector(repo_path)
    detector.long_function_threshold = 15
    smells = detector.detect_all()

Every analyzer exposes configuration options for tuning detection behavior.


Performance Characteristics

Analysis speed depends on repository size. A typical Flask app with 5,000 lines analyzes in under 5 seconds. A large Django project with 50,000 lines takes about 30 seconds. Massive repositories like the Linux kernel would take several minutes.

Memory usage is proportional to repository size. The analyzers load files into memory for parsing, so a repo with thousands of large files will use more RAM. Expect around 200-500 MB for typical projects.

The Llama2 model itself requires 4-8 GB of RAM depending on which variant you use. llama2:7b is the smallest and fastest. codellama:13b provides better quality at the cost of speed and memory.

Caching improves perceived performance significantly. Once you analyze a tab, the results stay in session state. Switching tabs is instant. Only re-analyzing or connecting a new repository clears the cache.


Use Cases

This tool shines in several scenarios:

Code Review Automation - Point it at a pull request, get instant feedback on architecture, quality, and security. Use the findings to guide your manual review.

Technical Due Diligence - Evaluating a codebase for acquisition or partnership? Run the analyzer to assess technical debt, security posture, and architectural soundness.

Onboarding - New developers can use this to understand an unfamiliar codebase quickly. The architecture analysis shows how things are organized. The AI assistant answers questions.

Refactoring Planning - Before a major refactor, analyze the current state. Identify god classes, duplicate code, and poor patterns. Use the findings to prioritize refactoring efforts.

Security Audits - Get a preliminary security scan before investing in a full penetration test. The tool catches common vulnerabilities that should be fixed regardless.

Portfolio Showcase - Demonstrate code quality to potential employers or clients. The full report provides objective metrics and professional presentation.


Limitations And Future Enhancements

The analyzer currently focuses on Python codebases. JavaScript, TypeScript, Java, and other languages are not yet supported. Adding new language support would require implementing language-specific parsers.

Architecture pattern detection relies on heuristics. Complex or unconventional implementations might not be recognized. The patterns detected are common ones—more esoteric patterns may be missed.

Security scanning catches known patterns but isn't a substitute for professional security testing. It won't find logic bugs, business logic flaws, or sophisticated attack vectors.

The AI assistant's knowledge is limited to the analysis results provided. It doesn't have access to external documentation, API references, or the ability to run code. Responses are based purely on static analysis findings.

Future enhancements could include multi-language support, custom rule definitions, integration with GitHub Actions, automated fix suggestions, and deeper AI integration that can propose refactorings.


Why Local AI Matters

Running Llama2 locally means your code never leaves your machine. This is crucial for proprietary codebases, client projects under NDA, or security-sensitive applications. Cloud-based AI services require uploading your code to their servers. That's a non-starter for many use cases.

Local AI also eliminates API costs. Analyze as many repositories as you want without worrying about token limits or monthly bills. For consultants, agencies, or anyone analyzing multiple projects, the cost savings add up quickly.

The trade-off is performance. Cloud models like GPT-4 are more capable and faster. But for code analysis, Llama2 and especially CodeLlama provide excellent results. The quality difference is minimal for most questions.


Getting Started Right Now

Install Ollama. Pull a model. Run the app. Paste a GitHub URL. That's it. Within minutes of reading this, you can be analyzing real repositories.

The learning curve is gentle. The UI is self-explanatory. The analyzers provide clear, actionable findings. And if you get stuck, the comprehensive documentation in the docs folder covers everything in detail.

This tool was built by developers, for developers. It solves real problems we encounter daily: understanding unfamiliar code, assessing quality, finding security issues, and making informed decisions about codebases.

Give it a try. Point it at your current project. See what it finds. You might be surprised.


License

MIT License. See LICENSE file for details.
