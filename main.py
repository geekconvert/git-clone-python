import argparse

def main():
    parser = argparse.ArgumentParser(description="Pygit - A simple git clone")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    ## init command
    init_parser = subparsers.add_parser("init", help="Initialize a new repository")
    init_parser.set_defaults(func=init)

main()