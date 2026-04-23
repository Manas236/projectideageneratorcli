import random
import json
from typing import List, Dict, Optional

class IdeaGenerator:
    """
    Generates project ideas based on user-defined constraints.
    """

    def __init__(self, idea_storage_file: str = "generated_ideas.json"):
        """
        Initializes the IdeaGenerator.

        Args:
            idea_storage_file: The path to the JSON file where ideas will be stored and retrieved.
        """
        self.idea_storage_file = idea_storage_file
        self.categories = [
            "cli_tool", "web_app", "script", "desktop_app",
            "game_development", "iot_project", "data_analysis",
            "api_service", "browser_extension", "mobile_app"
        ]
        self.difficulties = ["beginner", "intermediate", "advanced"]
        self.complexities = ["simple", "moderate", "complex"]
        self.technical_constraints = [
            "no machine learning", "sqlite only", "common libraries only",
            "asyncio required", "multi-threading", "cross-platform compatibility",
            "minimal external dependencies", "focus on performance",
            "user interface is secondary", "robust error handling",
            "testing is paramount"
        ]
        self.project_themes = [
            "productivity enhancer", "educational tool", "entertainment",
            "utility for daily life", "developer tool", "data visualization",
            "automation", "social interaction", "personal finance", "health and wellness"
        ]
        self.generated_ideas: List[Dict] = self._load_ideas()

    def _load_ideas(self) -> List[Dict]:
        """
        Loads previously generated ideas from the storage file.

        Returns:
            A list of dictionaries, each representing a generated idea.
        """
        try:
            with open(self.idea_storage_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_ideas(self) -> None:
        """
        Saves the current list of generated ideas to the storage file.
        """
        with open(self.idea_storage_file, 'w') as f:
            json.dump(self.generated_ideas, f, indent=4)

    def generate_idea(
        self,
        categories: Optional[List[str]] = None,
        difficulty: Optional[str] = None,
        complexity: Optional[str] = None,
        num_constraints: int = 2
    ) -> Dict:
        """
        Generates a single project idea based on provided constraints.

        Args:
            categories: A list of desired project categories. If None, random categories are chosen.
            difficulty: The desired difficulty level ('beginner', 'intermediate', 'advanced').
                        If None, a random difficulty is chosen.
            complexity: The desired complexity level ('simple', 'moderate', 'complex').
                        If None, a random complexity is chosen.
            num_constraints: The number of random technical constraints to include.

        Returns:
            A dictionary representing the generated project idea.
        """
        selected_categories = categories if categories else random.sample(self.categories, k=random.randint(1, 3))
        selected_difficulty = difficulty if difficulty in self.difficulties else random.choice(self.difficulties)
        selected_complexity = complexity if complexity in self.complexities else random.choice(self.complexities)
        selected_theme = random.choice(self.project_themes)

        # Ensure we don't pick more constraints than available
        num_constraints = min(num_constraints, len(self.technical_constraints))
        selected_constraints = random.sample(self.technical_constraints, k=num_constraints)

        idea = {
            "title": f"A {selected_complexity.capitalize()} {selected_theme.capitalize()} {random.choice(selected_categories).replace('_', ' ').title()}",
            "description": (
                f"Develop a {selected_complexity} project focusing on {selected_theme}. "
                f"It should be suitable for a {selected_difficulty} developer. "
                f"Key features might include..." # Placeholder for future expansion
            ),
            "category": selected_categories,
            "difficulty": selected_difficulty,
            "complexity": selected_complexity,
            "technical_constraints": selected_constraints,
            "theme": selected_theme
        }

        self.generated_ideas.append(idea)
        self._save_ideas()
        return idea

    def get_past_ideas(self) -> List[Dict]:
        """
        Retrieves all previously generated ideas.

        Returns:
            A list of dictionaries, each representing a generated idea.
        """
        return self.generated_ideas

    def get_idea_by_index(self, index: int) -> Optional[Dict]:
        """
        Retrieves a specific idea by its index.

        Args:
            index: The 0-based index of the idea to retrieve.

        Returns:
            The idea dictionary if the index is valid, otherwise None.
        """
        if 0 <= index < len(self.generated_ideas):
            return self.generated_ideas[index]
        return None

    def clear_all_ideas(self) -> None:
        """
        Clears all stored generated ideas and the storage file.
        """
        self.generated_ideas = []
        self._save_ideas()

if __name__ == '__main__':
    # Example Usage
    generator = IdeaGenerator()

    # Generate a random idea
    random_idea = generator.generate_idea()
    print("--- Random Idea ---")
    print(json.dumps(random_idea, indent=4))
    print("-" * 20)

    # Generate an idea with specific constraints
    cli_idea = generator.generate_idea(categories=["cli_tool"], difficulty="intermediate", complexity="moderate", num_constraints=3)
    print("--- CLI Idea ---")
    print(json.dumps(cli_idea, indent=4))
    print("-" * 20)

    web_idea = generator.generate_idea(categories=["web_app"], complexity="complex", num_constraints=1)
    print("--- Web App Idea ---")
    print(json.dumps(web_idea, indent=4))
    print("-" * 20)

    # Retrieve all past ideas
    all_ideas = generator.get_past_ideas()
    print(f"--- Total {len(all_ideas)} Ideas Generated ---")
    for i, idea in enumerate(all_ideas):
        print(f"{i}. {idea['title']}")
    print("-" * 20)

    # Retrieve a specific idea by index
    specific_idea = generator.get_idea_by_index(0)
    if specific_idea:
        print("--- Specific Idea (Index 0) ---")
        print(json.dumps(specific_idea, indent=4))
        print("-" * 20)

    # Uncomment to clear all ideas
    # generator.clear_all_ideas()
    # print("All ideas cleared.")
    # print(f"Current number of ideas: {len(generator.get_past_ideas())}")