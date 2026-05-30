import argparse
import subprocess
import sys


def run_command(command):
    """Ejecuta un comando de consola y muestra su salida."""
    try:
        result = subprocess.run(
            command, shell=True, check=True, text=True, capture_output=True
        )
        if result.stdout:
            print(result.stdout.strip())
    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar: {command}", file=sys.stderr)
        if e.stderr:
            print(e.stderr.strip(), file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Automatiza git add, commit y push. Soporta subcomando 'init' para inicializar repositorios."
    )
    subparsers = parser.add_subparsers(dest="command", required=False)

    parser_default = subparsers.add_parser("commit", help="Agregar, commitear y pushear cambios (comportamiento por defecto).")
    parser_default.add_argument(
        "-m",
        "--message",
        required=True,
        help="Mensaje para el commit de Git",
    )

    parser_init = subparsers.add_parser("init", help="Inicializar repo, crear commit, configurar remote y pushear a main.")
    parser_init.add_argument(
        "-r",
        "--remote",
        required=True,
        help="URL remota del repositorio (ej. https://github.com/user/repo.git)",
    )
    parser_init.add_argument(
        "-m",
        "--message",
        required=True,
        help="Mensaje para el commit inicial",
    )

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    if args.command == "init":
        print("Inicializando repositorio git local...")
        run_command("git init")
        print("Agregando archivos...")
        run_command("git add .")
        print(f'Creando commit inicial: "{args.message}"...')
        run_command(f'git commit -m "{args.message}"')

        remote_cmd = f"git remote add origin {args.remote}"
        try:
            print(f"Configurando remote 'origin' -> {args.remote} ...")
            run_command(remote_cmd)
        except SystemExit:
            print("El remote 'origin' ya existe o ocurrió un error en 'remote add'. Intentando 'set-url'...")
            run_command(f"git remote set-url origin {args.remote}")

        print("Realizando push inicial a 'main' con upstream...")
        run_command("git push -u origin main")

        print("¡Repositorio inicializado y push completado!")

    else:
        print("Agregando cambios...")
        run_command("git add .")
        print(f'Creando commit: "{args.message}"...')
        run_command(f'git commit -m "{args.message}"')
        print("Subiendo al repositorio remoto (push)...")
        run_command("git push")

        print("¡Proceso completado con éxito!")


if __name__ == "__main__":
    main()
