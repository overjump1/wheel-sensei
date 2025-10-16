import subprocess
from pathlib import Path


def run(cmd: str) -> None:
    """Run a shell command safely."""
    print(f"\n>> {cmd}")
    subprocess.check_call(cmd, shell=True)


def main(
    requirements_file: str = "requirements.txt",
    wheel_dir: str = "wheels",
    python_version: str = "312",
    platform: str = "win_amd64",
) -> None:
    """
    Create platform specific wheels for all required packages
    """
    wheel_dir_path = Path(wheel_dir)
    wheel_dir_path.mkdir(exist_ok=True)

    if not Path(requirements_file).exists():
        print(f"{requirements_file} not found, creating from pip freeze...")
        run(f"pip freeze > {requirements_file}")

    print("\n--- Downloading Windows x64 wheels ---")
    run(
        f"pip download -r {requirements_file} -d {wheel_dir} "
        f"--only-binary=:all: "
        f"--platform {platform} "
        f"--implementation cp "
        f"--python-version {python_version} "
        f"--abi cp{python_version}"
    )

    print("\n✅ Done! Windows x64 wheels saved in:", wheel_dir_path)


if __name__ == "__main__":
    main()
