import json
import os
from typing import List, Dict, Any

class IdeaStorage:
    """
    Handles the persistence of generated project ideas.
    Ideas are stored in a JSON file.
    """

    def __init__(self, storage_file: str = "generated_ideas.json"):
        """
        Initializes the IdeaStorage.

        Args:
            storage_file: The path to the JSON file where ideas will be stored.
        """
        self.storage_file = storage_file
        self._ensure_storage_exists()

    def _ensure_storage_exists(self) -> None:
        """
        Ensures that the storage file exists, creating it if it doesn't.
        """
        if not os.path.exists(self.storage_file):
            with open(self.storage_file, 'w') as f:
                json.dump([], f)

    def load_ideas(self) -> List[Dict[str, Any]]:
        """
        Loads all stored project ideas from the storage file.

        Returns:
            A list of dictionaries, where each dictionary represents a project idea.
            Returns an empty list if the file is empty or an error occurs.
        """
        try:
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_idea(self, idea: Dict[str, Any]) -> None:
        """
        Saves a single project idea to the storage file.
        Appends the new idea to the existing list.

        Args:
            idea: A dictionary representing the project idea to save.
        """
        all_ideas = self.load_ideas()
        all_ideas.append(idea)
        self._write_ideas(all_ideas)

    def save_ideas(self, ideas: List[Dict[str, Any]]) -> None:
        """
        Saves a list of project ideas to the storage file.
        This will overwrite the existing content with the provided list.

        Args:
            ideas: A list of dictionaries, where each dictionary represents a project idea.
        """
        self._write_ideas(ideas)

    def _write_ideas(self, ideas: List[Dict[str, Any]]) -> None:
        """
        Writes a list of ideas to the storage file.

        Args:
            ideas: A list of dictionaries representing the project ideas to write.
        """
        try:
            with open(self.storage_file, 'w') as f:
                json.dump(ideas, f, indent=4)
        except IOError as e:
            print(f"Error writing to storage file {self.storage_file}: {e}")

    def clear_storage(self) -> None:
        """
        Clears all stored ideas by overwriting the storage file with an empty list.
        """
        self._write_ideas([])