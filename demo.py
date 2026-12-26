#!/usr/bin/env python3
"""demo.py — CI demo entry point (`python demo.py`).

Runs the FLUX v3.0 tutor demo: compile @unit lessons to bytecode, execute
them on the TutorVM, and print the student transcript.
"""
from cocapn_tutor_flux import main

if __name__ == "__main__":
    raise SystemExit(main())
