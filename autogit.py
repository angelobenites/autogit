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
        print(f"❌ Error al ejecutar: {command}", file=sys.stderr)
        if e.stderr:
            print(e.stderr.strip(), file=sys.stderr)
        sys.exit(1)


def main():
    # Configurar el manejador de argumentos de línea de comandos
    parser = argparse.ArgumentParser(
        description="Automatiza git add, commit y push."
    )
    parser.add_argument(
        "-m",
        "--message",
        required=True,
        help="Mensaje para el commit de Git",
    )

    args = parser.parse_args()

    # Ejecución de la secuencia de comandos Git
    print("📦 Agregando cambios...")
    run_command("git add .")

    print(f'💾 Creando commit: "{args.message}"...')
    run_command(f'git commit -m "{args.message}"')

    print("🚀 Subiendo al repositorio remoto (push)...")
    run_command("git push")

    print("✅ ¡Proceso completado con éxito!")


if __name__ == "__main__":
    main()
