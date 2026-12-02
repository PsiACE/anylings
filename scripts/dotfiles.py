import shutil
from pathlib import Path

from duty import duty

from .common import ROOT

SOURCE = str(ROOT / "dotfiles")


@duty
def apply_dotfiles(ctx, dry_run: bool = False):
    """Apply the managed dotfiles and install global mise tools."""
    command = ["chezmoi", "apply", "--source", SOURCE]
    if dry_run:
        command.extend(["--dry-run", "--verbose"])
    ctx.run(command, capture=False)
    if not dry_run:
        mise = shutil.which("mise") or str(Path.home() / ".local/bin/mise")
        ctx.run([mise, "install"], workdir=Path.home(), capture=False)


@duty
def diff_dotfiles(ctx):
    """Show changes to the managed dotfiles."""
    ctx.run(["chezmoi", "diff", "--source", SOURCE], capture=False)
