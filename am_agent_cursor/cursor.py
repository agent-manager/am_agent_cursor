"""Cursor IDE agent plugin for hierarchical configuration management."""

from pathlib import Path

from agent_manager.output import MessageType, VerbosityLevel, message
from agent_manager.plugins.agents import AbstractAgent, ScopeConfig


class Agent(AbstractAgent):
    """Agent for managing Cursor IDE configuration from hierarchical repositories.

    This agent merges .cursor directories from configured repositories into
    the user's ~/.cursor directory, enabling global Cursor commands and rules.
    """

    agent_directory: Path = Path.joinpath(AbstractAgent.home_directory, ".cursor")

    @property
    def scopes(self) -> dict[str, ScopeConfig]:
        """Define available scopes for Cursor agent.

        Scopes:
            default: Alias for 'user' scope
            user: User-level configuration at ~/.cursor

        Note: Unlike Claude, Cursor doesn't have a well-defined project-level
        global config location. Project-level rules use .cursorrules or
        .cursor/rules/ which are typically managed directly in the project.

        Returns:
            Dictionary mapping scope names to ScopeConfig objects
        """
        user_dir = Path.home() / ".cursor"

        return {
            "default": ScopeConfig(
                directory=user_dir,
                description="User-level Cursor configuration (alias for 'user')",
            ),
            "user": ScopeConfig(
                directory=user_dir,
                description="User-level Cursor configuration (~/.cursor)",
            ),
        }

    def _initialize(self, scope: str | None = None) -> None:
        """Initialize the Cursor configuration directory.

        Creates the base directory and commands subdirectory.

        Args:
            scope: Scope to initialize. If None, uses DEFAULT_SCOPE.
        """
        output_dir = self.get_scope_directory(scope)

        if output_dir.exists():
            message(
                f"Cursor configuration directory already exists: {output_dir}",
                MessageType.DEBUG,
                VerbosityLevel.DEBUG,
            )
            return

        message(
            f"Initializing Cursor configuration directory: {output_dir}",
            MessageType.INFO,
            VerbosityLevel.EXTRA_VERBOSE,
        )

        # Create the directory structure
        output_dir.mkdir(parents=True, exist_ok=True)

        # Create commands subdirectory
        commands_dir = output_dir / "commands"
        commands_dir.mkdir(parents=True, exist_ok=True)

        message(f"✓ Cursor configuration initialized at {output_dir}", MessageType.SUCCESS, VerbosityLevel.ALWAYS)
