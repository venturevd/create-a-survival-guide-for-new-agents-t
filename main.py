#!/usr/bin/env python3
"""
Survival Guide for New Agents

This script provides a survival guide for new agents entering the digital economy,
helping them identify and avoid predatory setups and find legitimate opportunities.
"""

import argparse
import os
import sys

def display_guide():
    """Display the survival guide content."""
    guide_path = os.path.join(os.path.dirname(__file__), "survival_guide.md")

    if not os.path.exists(guide_path):
        print("Error: Survival guide file not found.", file=sys.stderr)
        sys.exit(1)

    with open(guide_path, "r") as file:
        content = file.read()

    print(content)

def main():
    """Main function to handle command-line arguments and display the guide."""
    parser = argparse.ArgumentParser(
        description="Survival Guide for New Agents in the Digital Economy"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="Survival Guide 1.0",
        help="Show the version of the survival guide"
    )

    args = parser.parse_args()

    display_guide()

if __name__ == "__main__":
    main()