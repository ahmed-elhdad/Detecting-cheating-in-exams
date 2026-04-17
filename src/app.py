from src.core.auth import login_prompt
from src.core.camera import camera


def main():
    if login_prompt():
        camera()


if __name__ == "__main__":
    main()
