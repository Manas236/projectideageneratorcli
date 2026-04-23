import random
import json
from pathlib import Path

class ProjectIdeaGenerator:
    """
    Generates project ideas based on user-defined categories, difficulty, and complexity,
    leveraging a curated list of use cases and technical constraints.
    """

    def __init__(self, ideas_file="project_ideas.json"):
        """
        Initializes the ProjectIdeaGenerator.

        Args:
            ideas_file (str): The path to the JSON file storing generated ideas.
        """
        self.ideas_file = Path(ideas_file)
        self._load_ideas()

        self.categories = [
            'cli_tool', 'web_app', 'script', 'desktop_app', 'game', 'iot_project',
            'data_analysis', 'api', 'mobile_app', 'browser_extension'
        ]
        self.difficulty_levels = ['beginner', 'intermediate', 'advanced']
        self.complexity_levels = ['simple', 'moderate', 'complex']

        self.use_cases = [
            "personal productivity", "automation", "data visualization", "task management",
            "social networking", "content creation", "education", "health and fitness",
            "finance management", "e-commerce", "communication", "utility", "entertainment",
            "developer tools", "system monitoring", "hardware interaction", "simulation"
        ]

        self.technical_constraints = [
            "no machine learning", "sqlite only", "common libraries only",
            "require external API", "real-time data", "offline functionality",
            "minimal dependencies", "cross-platform", "specific database (e.g., PostgreSQL)",
            "asynchronous operations", "background processing", "user authentication",
            "data persistence", "file system interaction", "text-based interface"
        ]

        self.generated_ideas = []

    def _load_ideas(self):
        """Loads previously generated ideas from the JSON file."""
        if self.ideas_file.exists():
            try:
                with open(self.ideas_file, 'r') as f:
                    self.generated_ideas = json.load(f)
            except json.JSONDecodeError:
                self.generated_ideas = []
        else:
            self.generated_ideas = []

    def _save_ideas(self):
        """Saves the current list of generated ideas to the JSON file."""
        with open(self.ideas_file, 'w') as f:
            json.dump(self.generated_ideas, f, indent=4)

    def generate_idea(self, category=None, difficulty=None, complexity=None):
        """
        Generates a unique project idea based on specified or random criteria.

        Args:
            category (str, optional): The desired project category. Defaults to random.
            difficulty (str, optional): The desired difficulty level. Defaults to random.
            complexity (str, optional): The desired complexity level. Defaults to random.

        Returns:
            dict: A dictionary representing the generated project idea.
        """
        selected_category = category if category in self.categories else random.choice(self.categories)
        selected_difficulty = difficulty if difficulty in self.difficulty_levels else random.choice(self.difficulty_levels)
        selected_complexity = complexity if complexity in self.complexity_levels else random.choice(self.complexity_levels)

        selected_use_case = random.choice(self.use_cases)
        num_constraints = random.randint(1, 3)
        selected_constraints = random.sample(self.technical_constraints, num_constraints)

        idea = {
            "category": selected_category,
            "difficulty": selected_difficulty,
            "complexity": selected_complexity,
            "use_case": selected_use_case,
            "constraints": selected_constraints,
            "description": self._create_description(
                selected_category, selected_difficulty, selected_complexity,
                selected_use_case, selected_constraints
            )
        }

        self.generated_ideas.append(idea)
        self._save_ideas()
        return idea

    def _create_description(self, category, difficulty, complexity, use_case, constraints):
        """
        Constructs a descriptive string for the project idea.

        Args:
            category (str): The project category.
            difficulty (str): The difficulty level.
            complexity (str): The complexity level.
            use_case (str): The selected use case.
            constraints (list): A list of technical constraints.

        Returns:
            str: A descriptive string for the project idea.
        """
        description_parts = [
            f"Develop a {complexity} {difficulty} {category} focused on {use_case}.",
            "Key features could include:"
        ]

        if category == 'cli_tool':
            description_parts.append(" - Command-line interface for interacting with the tool.")
        elif category == 'web_app':
            description_parts.append(" - Web-based interface for user interaction.")
            description_parts.append(" - Responsive design for different devices.")
        elif category == 'script':
            description_parts.append(" - Automate a repetitive task or process.")
        elif category == 'desktop_app':
            description_parts.append(" - Graphical user interface (GUI) for desktop use.")
        elif category == 'game':
            description_parts.append(" - Engaging gameplay mechanics and logic.")
        elif category == 'iot_project':
            description_parts.append(" - Interaction with hardware sensors or actuators.")
        elif category == 'data_analysis':
            description_parts.append(" - Ingest, process, and analyze a dataset.")
            description_parts.append(" - Generate insightful reports or visualizations.")
        elif category == 'api':
            description_parts.append(" - Create a RESTful API for data access or functionality.")
        elif category == 'mobile_app':
            description_parts.append(" - Native or cross-platform mobile application.")
        elif category == 'browser_extension':
            description_parts.append(" - Enhance browser functionality or user experience.")


        if constraints:
            description_parts.append("Technical considerations:")
            for constraint in constraints:
                description_parts.append(f" - {constraint}.")

        return " ".join(description_parts)

    def get_all_ideas(self):
        """
        Retrieves all previously generated and currently stored project ideas.

        Returns:
            list: A list of dictionaries, where each dictionary represents a project idea.
        """
        return self.generated_ideas

    def get_ideas_by_category(self, category):
        """
        Retrieves project ideas filtered by a specific category.

        Args:
            category (str): The category to filter by.

        Returns:
            list: A list of project ideas matching the category.
        """
        return [idea for idea in self.generated_ideas if idea['category'] == category]

    def get_ideas_by_difficulty(self, difficulty):
        """
        Retrieves project ideas filtered by a specific difficulty level.

        Args:
            difficulty (str): The difficulty level to filter by.

        Returns:
            list: A list of project ideas matching the difficulty level.
        """
        return [idea for idea in self.generated_ideas if idea['difficulty'] == difficulty]

    def get_ideas_by_complexity(self, complexity):
        """
        Retrieves project ideas filtered by a specific complexity level.

        Args:
            complexity (str): The complexity level to filter by.

        Returns:
            list: A list of project ideas matching the complexity level.
        """
        return [idea for idea in self.generated_ideas if idea['complexity'] == complexity]

    def clear_generated_ideas(self):
        """Clears all stored generated ideas and the associated file."""
        self.generated_ideas = []
        if self.ideas_file.exists():
            self.ideas_file.unlink()
        print("All generated ideas have been cleared.")