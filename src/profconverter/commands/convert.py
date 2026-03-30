import typer
from pathlib import Path
from typing import Optional

app = typer.Typer(
    name="profconv",
    help="Convert profile files into RDF or generate conversion reports.",
    add_completion=False,
)

@app.command()
def convert(
    direction: str = typer.Argument(
        ...,
        help="Conversion direction: idn2roc or roc2idn",
        case_sensitive=False,
        show_choices=True,
        # restrict to only two options
        metavar="DIRECTION",
    ),
    input_file: Path = typer.Argument(
        ...,
        exists=True,
        file_okay=True,
        dir_okay=False,
        readable=True,
        help="Input profile file to convert",
    ),
    report: bool = typer.Option(
        False,
        "--report",
        help="Print conversion report instead of RDF output",
    ),
    output: Optional[Path] = typer.Option(
        None,
        "-o",
        "--output",
        help="Write RDF output to file instead of stdout",
    ),
):
    """
    Convert a profile file into RDF or generate a conversion report.
    """

    # DIRECTION must be either 'idn2roc' or 'roc2idn'.
    direction = direction.lower()
    if direction not in ("idn2roc", "roc2idn"):
        typer.secho("Error: direction must be either 'idn2roc' or 'roc2idn'", fg=typer.colors.RED)
        raise typer.Exit(code=2)

    if rdf and report:
        typer.secho("Error: Choose only one of --rdf or --report", fg=typer.colors.RED)
        raise typer.Exit(code=2)

    if not rdf and not report:
        typer.secho(
            "Error: You must specify either --rdf or --report",
            fg=typer.colors.RED,
        )
        raise typer.Exit(code=2)

    typer.echo(f"Processing file: {input_file}")

    # ---- Placeholder for real conversion logic ----
    rdf_data = convert_to_rdf(input_file)
    report_data = generate_report(input_file)
    # -----------------------------------------------

    if rdf:
        if output:
            output.write_text(rdf_data, encoding="utf-8")
            typer.secho(f"RDF written to {output}", fg=typer.colors.GREEN)
        else:
            typer.echo(rdf_data)

    if report:
        typer.echo(report_data)


def convert_to_rdf(path: Path) -> str:
    """
    Convert input file to RDF (placeholder implementation).
    Replace with your real conversion logic.
    """
    return f"""@prefix ex: <http://example.org/> .

ex:profile ex:source "{path.name}" ;
           ex:converted "true" .
"""


def generate_report(path: Path) -> str:
    """
    Generate conversion report (placeholder implementation).
    Replace with your real reporting logic.
    """
    return f"""
Conversion Report
=================
Input file : {path}
Status     : Success
Triples    : 42
Warnings   : 0
Errors     : 0
"""
