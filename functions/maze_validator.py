
def validate_maze(maze):
    """
    Validate the maze structure and its symbols.
    Returns:
        True if the maze is valid.
        Raises ValueError if the maze is invalid.
    """

    # 1. Check that the maze is not empty
    if not maze:
        raise ValueError("Maze cannot be empty.")

    # 2. Check that the maze is a list
    if not isinstance(maze, list):
        raise ValueError("Maze must be a list.")

    # 3. Check that every row is a non-empty list
    if not all(isinstance(row, list) and len(row) > 0 for row in maze):
        raise ValueError("Each row must be a non-empty list.")

    # 4. Check that the maze is rectangular
    row_length = len(maze[0])

    for row in maze:
        if len(row) != row_length:
            raise ValueError("Maze must be rectangular.")

    # 5. Define valid symbols
    valid_symbols = {"S", "E", ".", "#"}

    # 6. Count start and exit positions
    start_count = 0
    exit_count = 0

    # 7. Check every cell in the maze
    for row in maze:
        for cell in row:

            if cell not in valid_symbols:
                raise ValueError(f"Invalid symbol found: {cell}")

            if cell == "S":
                start_count += 1

            elif cell == "E":
                exit_count += 1

    # 8. Check exactly one start
    if start_count != 1:
        raise ValueError("Maze must contain exactly one start (S).")

    # 9. Check exactly one exit
    if exit_count != 1:
        raise ValueError("Maze must contain exactly one exit (E).")

    return True


