# config.py

# Project Title: ProjectIdeaGeneratorCLI
# Project Description: A command-line interface (CLI) tool designed to spark creativity by generating unique project ideas tailored to user-defined constraints. Users can specify categories (e.g., 'cli_tool', 'web_app', 'script'), difficulty levels (beginner, intermediate, advanced), and desired complexity. The tool will then combine these inputs with a curated list of real-world use cases and technical constraints (like 'no machine learning', 'sqlite only', 'common libraries') to produce novel project concepts. It can also store and retrieve past generated ideas for reference. This project addresses the common developer challenge of 'what to build next' by providing a structured and inspiring brainstorming assistant.

# Module: utils
# Dependencies: []

# --- Configuration Constants ---

# Default values
DEFAULT_CATEGORY = "any"
DEFAULT_DIFFICULTY = "any"
DEFAULT_COMPLEXITY = "any"

# Available categories
AVAILABLE_CATEGORIES = ["cli_tool", "web_app", "script", "desktop_app", "game", "library", "api", "database_project", "iot", "any"]

# Available difficulty levels
AVAILABLE_DIFFICULTIES = ["beginner", "intermediate", "advanced", "any"]

# Available complexity levels (can be more freeform, but for structure, we can define some)
AVAILABLE_COMPLEXITIES = ["simple", "moderate", "complex", "any"]

# Technical constraints that can be applied
AVAILABLE_TECHNICAL_CONSTRAINTS = [
    "no_machine_learning",
    "sqlite_only",
    "common_libraries",
    "external_api_usage",
    "minimal_dependencies",
    "performance_focused",
    "user_interface_heavy",
    "data_processing_heavy",
    "background_task_oriented",
    "no_database",
    "any",
]

# --- Data Storage Configuration ---

# Default path for storing generated ideas. This can be overridden by user configuration.
DEFAULT_IDEAS_FILE = "generated_ideas.json"

# --- Idea Generation Templates (Examples) ---
# These are basic templates. The actual generation logic will combine these with user inputs.
# More sophisticated templates can be added or loaded dynamically.

IDEA_TEMPLATES = [
    {
        "category": "cli_tool",
        "difficulty": "beginner",
        "complexity": "simple",
        "description": "A simple CLI tool to {action} {noun}.",
        "use_cases": ["file_management", "text_manipulation", "system_monitoring"],
        "constraints": ["common_libraries", "minimal_dependencies"],
    },
    {
        "category": "web_app",
        "difficulty": "intermediate",
        "complexity": "moderate",
        "description": "A web application that allows users to {action} {noun} and {action2} them.",
        "use_cases": ["task_management", "note_taking", "simple_social_features"],
        "constraints": ["external_api_usage", "sqlite_only"],
    },
    {
        "category": "script",
        "difficulty": "advanced",
        "complexity": "complex",
        "description": "An advanced script to automate {noun} by {technique}.",
        "use_cases": ["data_analysis", "system_automation", "web_scraping"],
        "constraints": ["performance_focused", "data_processing_heavy"],
    },
    {
        "category": "game",
        "difficulty": "intermediate",
        "complexity": "moderate",
        "description": "A {genre} game where players {objective}.",
        "use_cases": ["puzzle_games", "arcade_games", "strategy_games"],
        "constraints": ["user_interface_heavy", "minimal_dependencies"],
    },
]

# --- Placeholder Data for Generation ---
# These lists are used to fill in the blanks in the IDEA_TEMPLATES.
# The actual generation logic will expand on these significantly.

ACTIONS = [
    "manage", "organize", "track", "analyze", "visualize", "generate", "convert", "validate",
    "monitor", "search", "filter", "sort", "backup", "restore", "sync", "schedule", "notify"
]

NOUNS = [
    "files", "tasks", "notes", "expenses", "contacts", "recipes", "books", "movies",
    "code snippets", "passwords", "bookmarks", "settings", "logs", "data", "emails", "projects"
]

ACTIONS_2 = [
    "edit", "delete", "share", "categorize", "tag", "archive", "export", "import",
    "comment on", "rate", "review", "prioritize", "mark as complete"
]

TECHNIQUES = [
    "parsing large datasets", "interfacing with external APIs", "real-time data streaming",
    "complex algorithm implementation", "cross-platform compatibility", "robust error handling",
    "efficient memory management"
]

GENRES = [
    "text-based adventure", "tile-based RPG", "puzzle", "platformer", "strategy", "simulation"
]

OBJECTIVES = [
    "solve puzzles to progress", "defeat enemies", "build a civilization", "manage resources",
    "explore a vast world", "compete against other players"
]