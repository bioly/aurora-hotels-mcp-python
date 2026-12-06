
"""Application server entry point."""

import uvicorn


def main() -> None:
    """Start the Aurora Hotels HTTP server."""

    uvicorn.run(
        "aurora_hotels.main:app",
        host="127.0.0.1",
        port=8080,
    )


if __name__ == "__main__":
    main()
