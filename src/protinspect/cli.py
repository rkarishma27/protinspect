import typer

from .analyzer import (
    count_chains,
    get_resolution,
    detect_ligands,
    get_missing_residues
)

from .utils import (
    show_chain_table,
    show_resolution,
    show_ligands,
    show_missing_residues
)

app = typer.Typer()


@app.command()
def chains(file: str):

    data = count_chains(file)

    show_chain_table(data)


@app.command()
def resolution(file: str):

    data = get_resolution(file)

    show_resolution(data)


@app.command()
def ligands(file: str):

    data = detect_ligands(file)

    show_ligands(data)


@app.command()
def missing(file: str):

    data = get_missing_residues(file)

    show_missing_residues(data)


@app.command()
def all(file: str):

    show_chain_table(
        count_chains(file)
    )

    show_resolution(
        get_resolution(file)
    )

    show_ligands(
        detect_ligands(file)
    )

    show_missing_residues(
        get_missing_residues(file)
    )


if __name__ == "__main__":
    app()