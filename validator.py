import config

def is_valid_category(category):
    """
    Validates if a given category is present in the allowed categories.

    Args:
        category (str): The category to validate.

    Returns:
        bool: True if the category is valid, False otherwise.
    """
    return category in config.ALLOWED_CATEGORIES

def is_valid_difficulty(difficulty):
    """
    Validates if a given difficulty level is present in the allowed difficulty levels.

    Args:
        difficulty (str): The difficulty level to validate.

    Returns:
        bool: True if the difficulty level is valid, False otherwise.
    """
    return difficulty in config.ALLOWED_DIFFICULTIES

def is_valid_complexity(complexity):
    """
    Validates if a given complexity level is present in the allowed complexity levels.

    Args:
        complexity (str): The complexity level to validate.

    Returns:
        bool: True if the complexity level is valid, False otherwise.
    """
    return complexity in config.ALLOWED_COMPLEXITIES

def is_valid_tech_constraint(constraint):
    """
    Validates if a given technical constraint is present in the allowed technical constraints.

    Args:
        constraint (str): The technical constraint to validate.

    Returns:
        bool: True if the technical constraint is valid, False otherwise.
    """
    return constraint in config.ALLOWED_TECH_CONSTRAINTS

def validate_project_idea_inputs(categories, difficulties, complexities, tech_constraints):
    """
    Validates a list of inputs for generating a project idea.

    Args:
        categories (list): A list of strings representing project categories.
        difficulties (list): A list of strings representing project difficulty levels.
        complexities (list): A list of strings representing project complexity levels.
        tech_constraints (list): A list of strings representing technical constraints.

    Returns:
        tuple: A tuple containing two lists:
               - list: Validated categories.
               - list: Invalid categories found.
               - list: Validated difficulties.
               - list: Invalid difficulties found.
               - list: Validated complexities.
               - list: Invalid complexities found.
               - list: Validated technical constraints.
               - list: Invalid technical constraints found.
    """
    valid_cats = []
    invalid_cats = []
    for cat in categories:
        if is_valid_category(cat):
            valid_cats.append(cat)
        else:
            invalid_cats.append(cat)

    valid_diffs = []
    invalid_diffs = []
    for diff in difficulties:
        if is_valid_difficulty(diff):
            valid_diffs.append(diff)
        else:
            invalid_diffs.append(diff)

    valid_complexities = []
    invalid_complexities = []
    for comp in complexities:
        if is_valid_complexity(comp):
            valid_complexities.append(comp)
        else:
            invalid_complexities.append(comp)

    valid_constraints = []
    invalid_constraints = []
    for constraint in tech_constraints:
        if is_valid_tech_constraint(constraint):
            valid_constraints.append(constraint)
        else:
            invalid_constraints.append(constraint)

    return (valid_cats, invalid_cats,
            valid_diffs, invalid_diffs,
            valid_complexities, invalid_complexities,
            valid_constraints, invalid_constraints)