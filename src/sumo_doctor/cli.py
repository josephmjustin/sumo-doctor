from pathlib import Path

import click


@click.group()
def main():
    pass


@main.command()
@click.option(
    "--network",
    "network",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to a .net.xml SUMO network file.",
)
def diagnose(network: Path):
    click.echo(f"Diagnosing: {network}")


if __name__ == "__main__":
    main()
