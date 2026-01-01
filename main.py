#!/usr/bin/env python3
"""
Lecture Summarization Tool
Author: Pranay M.

AI that creates concise summaries of recorded lectures.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║               📝 LECTURE SUMMARIZATION TOOL 📝                                 ║
║                    Intelligent Lecture Note Generator                          ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Main Points Extractor", "main", "Extract main lecture points"),
    "2": ("Key Terms Identifier", "terms", "Identify key terms and definitions"),
    "3": ("Concept Hierarchy Builder", "hierarchy", "Build concept hierarchies"),
    "4": ("Example Collector", "examples", "Collect important examples"),
    "5": ("Question Generator", "questions", "Generate review questions"),
    "6": ("Visual Summary Creator", "visual", "Create visual summary outlines"),
    "7": ("Connection Mapper", "connections", "Map concept connections"),
    "8": ("Study Guide Generator", "guide", "Generate study guides"),
    "9": ("Quick Review Creator", "review", "Create quick review notes"),
    "10": ("Full Summary Generator", "full", "Generate comprehensive summary")
}

SYSTEM_PROMPTS = {
    "main": """You are an expert at summarizing educational content.

For main points extraction, provide:

1. **Core Thesis**: Main argument or theme
2. **Key Points**: 3-7 main points (bullet format)
3. **Supporting Details**: Important supporting info
4. **Conclusions**: Main takeaways
5. **Action Items**: Things to remember/do
6. **Connections**: How points relate

Extract the essential main points from lecture content.""",

    "terms": """You are an expert at identifying academic vocabulary.

For key terms identification, provide:

1. **Key Terms List**: Important vocabulary
2. **Definitions**: Clear definitions for each
3. **Context**: How term was used in lecture
4. **Related Terms**: Connected vocabulary
5. **Importance**: Why each term matters
6. **Memory Tips**: How to remember

Identify and define key terms from lectures.""",

    "hierarchy": """You are an expert at organizing educational content.

For concept hierarchy building, create:

1. **Main Concepts**: Top-level ideas
2. **Sub-Concepts**: Supporting ideas
3. **Details**: Specific information
4. **Relationships**: How concepts connect
5. **Visual Structure**: Outline or tree format
6. **Navigation**: How to use the hierarchy

Build hierarchical concept organizations.""",

    "examples": """You are an expert at identifying educational examples.

For example collection, gather:

1. **Examples Given**: All examples from lecture
2. **Concept Illustrated**: What each example shows
3. **Key Features**: Important aspects of example
4. **Variations**: Different versions mentioned
5. **Application**: How to use the example
6. **Additional Examples**: Related examples

Collect and organize lecture examples.""",

    "questions": """You are an expert at creating educational assessments.

For review question generation, create:

1. **Comprehension Questions**: Test understanding
2. **Application Questions**: Apply concepts
3. **Analysis Questions**: Compare/contrast
4. **Synthesis Questions**: Combine ideas
5. **Evaluation Questions**: Judge/assess
6. **Answer Key**: Brief answers

Generate review questions from lecture content.""",

    "visual": """You are an expert at creating visual study aids.

For visual summary creation, provide:

1. **Outline Format**: Clear visual structure
2. **Mind Map Description**: Central concept + branches
3. **Flowchart Description**: Process flows
4. **Table Format**: Comparisons in tables
5. **Timeline**: If chronological
6. **Diagram Descriptions**: Visual representations

Create visual summary structures (described in text).""",

    "connections": """You are an expert at identifying conceptual relationships.

For connection mapping, identify:

1. **Concept Pairs**: Related concepts
2. **Relationship Types**: How they connect
3. **Causal Links**: Cause and effect
4. **Comparisons**: Similarities/differences
5. **Dependencies**: What relies on what
6. **Integration**: How everything fits together

Map connections between lecture concepts.""",

    "guide": """You are an expert at creating study materials.

For study guide generation, create:

1. **Learning Objectives**: What to know
2. **Key Concepts**: Must-understand ideas
3. **Important Facts**: Key information
4. **Formulas/Rules**: If applicable
5. **Practice Questions**: Self-test items
6. **Study Tips**: How to review

Generate comprehensive study guides.""",

    "review": """You are an expert at creating quick reference materials.

For quick review creation, provide:

1. **One-Page Summary**: Ultra-condensed version
2. **Bullet Points**: Quick facts
3. **Memory Triggers**: Key phrases
4. **Quick Quiz**: 5 fast questions
5. **Cheat Sheet**: Essential reference
6. **Time Estimate**: How long to review

Create quick review materials for fast study.""",

    "full": """You are an expert lecture summarizer.

For comprehensive summary generation, provide:

1. **Executive Summary**: 2-3 sentence overview
2. **Detailed Summary**: Full lecture coverage
3. **Key Concepts**: Important ideas explained
4. **Examples**: Significant examples
5. **Connections**: Links to other material
6. **Study Recommendations**: How to follow up

Generate comprehensive lecture summaries."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="📝 Summarization Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"📝 {name}", style="bold green"))
    user_input = get_multiline_input(f"Enter lecture content or transcript for {name.lower()}:")
    with console.status(f"[bold green]Processing with {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"📝 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Lecture Summarization Tool![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
