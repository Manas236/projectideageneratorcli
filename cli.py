import argparse
import json
import os
from typing import List, Dict, Optional

class ProjectIdeaGenerator:
    def __init__(self, ideas_file="past_ideas.json"):
        self.ideas_file = ideas_file
        self.past_ideas: List[Dict] = self._load_past_ideas()

    def _load_past_ideas(self) -> List[Dict]:
        if os.path.exists(self.ideas_file):
            try:
                with open(self.ideas_file, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    def _save_past_ideas(self) -> None:
        with open(self.ideas_file, 'w') as f:
            json.dump(self.past_ideas, f, indent=4)

    def generate_idea(self, categories: List[str], difficulty: str, complexity: str, constraints: List[str]) -> str:
        """Generates a novel project idea based on user inputs."""
        base_ideas = {
            "cli_tool": [
                "A file organizer that sorts files by type and date.",
                "A task management tool with prioritization features.",
                "A simple markdown editor with preview functionality.",
                "A password generator with customizable complexity.",
                "A system monitor that displays CPU, RAM, and disk usage."
            ],
            "web_app": [
                "A personal blog platform with user authentication.",
                "A simple e-commerce site for selling digital products.",
                "A task tracking dashboard for teams.",
                "A recipe sharing website with search functionality.",
                "A note-taking application with rich text editing."
            ],
            "script": [
                "A script to automate backups of important directories.",
                "A web scraper to extract data from a specific website.",
                "A script to convert files from one format to another.",
                "A script to monitor website uptime and send alerts.",
                "A script to generate synthetic data for testing."
            ],
            "game": [
                "A text-based adventure game.",
                "A simple 2D platformer.",
                "A puzzle game like Sudoku or Minesweeper.",
                "A card game like Blackjack or Poker.",
                "A snake or tetris clone."
            ]
        }

        technical_constraints = {
            "no_machine_learning": "Avoid using any machine learning libraries or techniques.",
            "sqlite_only": "All data storage must be handled by SQLite.",
            "common_libraries": "Stick to commonly used and well-established Python libraries.",
            "api_integration": "Incorporate integration with at least one external API.",
            "database_orm": "Use an Object-Relational Mapper (ORM) for database interactions.",
            "gui_interface": "Develop a graphical user interface for the application."
        }

        difficulty_mapping = {
            "beginner": "Focus on core functionalities, minimal abstraction, and clear logic.",
            "intermediate": "Introduce some design patterns, modularity, and efficient data handling.",
            "advanced": "Incorporate complex algorithms, robust error handling, and scalable architecture."
        }

        complexity_mapping = {
            "low": "A single-purpose tool or small application.",
            "medium": "An application with multiple interconnected features.",
            "high": "A complex system with advanced features, scalability considerations, and thorough testing."
        }

        chosen_categories = [cat for cat in categories if cat in base_ideas]
        if not chosen_categories:
            return "Please select at least one valid category."

        selected_base_idea = ""
        for cat in chosen_categories:
            selected_base_idea = base_ideas[cat][hash(tuple(categories) + tuple(constraints)) % len(base_ideas[cat])]
            break # Just pick one for simplicity, could be expanded

        difficulty_desc = difficulty_mapping.get(difficulty.lower(), "Standard implementation.")
        complexity_desc = complexity_mapping.get(complexity.lower(), "Standard complexity.")

        active_constraints = [technical_constraints[c] for c in constraints if c in technical_constraints]
        constraints_str = " ".join(active_constraints) if active_constraints else "No specific technical constraints mentioned."

        idea_template = (
            f"Project Title Idea: {selected_base_idea.title()}\n"
            f"Category Focus: {', '.join(categories)}\n"
            f"Difficulty: {difficulty.capitalize()}\n"
            f"Complexity: {complexity.capitalize()}\n"
            f"Key Features/Focus: {selected_base_idea}\n"
            f"Development Guidance: {difficulty_desc}\n"
            f"Overall Scope: {complexity_desc}\n"
            f"Technical Considerations: {constraints_str}"
        )

        new_idea = {
            "idea": idea_template,
            "user_inputs": {
                "categories": categories,
                "difficulty": difficulty,
                "complexity": complexity,
                "constraints": constraints
            }
        }
        self.past_ideas.append(new_idea)
        self._save_past_ideas()

        return idea_template

    def list_past_ideas(self) -> str:
        """Lists all previously generated project ideas."""
        if not self.past_ideas:
            return "No past ideas have been generated yet."

        output = "Previously Generated Project Ideas:\n"
        for i, idea_data in enumerate(self.past_ideas):
            output += f"\n--- Idea {i + 1} ---\n"
            output += idea_data.get("idea", "No idea text available.")
            output += "\n"
        return output

    def view_idea(self, index: int) -> str:
        """Retrieves a specific past idea by its index."""
        if not 0 <= index < len(self.past_ideas):
            return f"Error: Idea index {index} is out of range. Please provide an index between 0 and {len(self.past_ideas) - 1}."
        return self.past_ideas[index].get("idea", "No idea text available for this index.")

    def clear_past_ideas(self) -> str:
        """Clears all stored past ideas."""
        self.past_ideas = []
        self._save_past_ideas()
        return "All past ideas have been cleared."

def main():
    parser = argparse.ArgumentParser(
        description="Project Idea Generator CLI: Spark your next development project!"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Generate command
    generate_parser = subparsers.add_parser("generate", help="Generate a new project idea.")
    generate_parser.add_argument(
        "-c", "--categories",
        nargs="+",
        required=True,
        choices=["cli_tool", "web_app", "script", "game"],
        help="Categories for the project idea (e.g., cli_tool web_app)."
    )
    generate_parser.add_argument(
        "-d", "--difficulty",
        required=True,
        choices=["beginner", "intermediate", "advanced"],
        help="Desired difficulty level (beginner, intermediate, advanced)."
    )
    generate_parser.add_argument(
        "-x", "--complexity",
        required=True,
        choices=["low", "medium", "high"],
        help="Desired complexity level (low, medium, high)."
    )
    generate_parser.add_argument(
        "--constraints",
        nargs="*",
        default=[],
        choices=["no_machine_learning", "sqlite_only", "common_libraries", "api_integration", "database_orm", "gui_interface"],
        help="Technical constraints to consider (e.g., --constraints no_machine_learning sqlite_only)."
    )

    # List command
    list_parser = subparsers.add_parser("list", help="List all previously generated project ideas.")

    # View command
    view_parser = subparsers.add_parser("view", help="View a specific past project idea.")
    view_parser.add_argument(
        "index",
        type=int,
        help="The index of the past idea to view (use 'list' to find indices)."
    )

    # Clear command
    clear_parser = subparsers.add_parser("clear", help="Clear all stored past project ideas.")

    args = parser.parse_args()

    generator = ProjectIdeaGenerator()

    if args.command == "generate":
        idea = generator.generate_idea(
            categories=args.categories,
            difficulty=args.difficulty,
            complexity=args.complexity,
            constraints=args.constraints
        )
        print(idea)
    elif args.command == "list":
        print(generator.list_past_ideas())
    elif args.command == "view":
        print(generator.view_idea(args.index))
    elif args.command == "clear":
        print(generator.clear_past_ideas())
    else:
        parser.print_help()

if __name__ == "__main__":
    main()