"""Streamlit Cloud entry point for the bundled prediction dashboard."""
from pathlib import Path
import os
import runpy
import sys
import tempfile
import zipfile

import streamlit as st


@st.cache_resource
def prepare_project():
    destination = Path(tempfile.mkdtemp(prefix="prediction-dashboard-"))
    with zipfile.ZipFile(Path(__file__).resolve().parent / "project_bundle.zip") as bundle:
        for member in bundle.infolist():
            target = (destination / member.filename).resolve()
            if not target.is_relative_to(destination.resolve()):
                raise ValueError("Invalid project archive path")
        bundle.extractall(destination)
    return destination / "bright-tech-prediction-system"


project = prepare_project()
os.chdir(project)
sys.path.insert(0, str(project))
runpy.run_path(str(project / "src/dashboard/app.py"), run_name="__main__")
