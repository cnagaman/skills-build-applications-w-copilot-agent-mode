# AGENTS Guide

This repository is a workshop scaffold for building the OctoFit Tracker app.
Use this file as the primary operational guide for coding agents.

## Start Here

1. Read project context in [README.md](README.md) and [docs/octofit_story.md](docs/octofit_story.md).
2. Follow setup and cross-cutting constraints in [.github/instructions/octofit_tracker_setup_project.instructions.md](.github/instructions/octofit_tracker_setup_project.instructions.md).
3. For backend work, follow [.github/instructions/octofit_tracker_django_backend.instructions.md](.github/instructions/octofit_tracker_django_backend.instructions.md).
4. For frontend work, follow [.github/instructions/octofit_tracker_react_frontend.instructions.md](.github/instructions/octofit_tracker_react_frontend.instructions.md).

## Non-Negotiable Workspace Rules

- Do not change directories during terminal execution.
- Always run commands with explicit paths or prefix options.
- Use only these ports:
  - 8000 public (Django)
  - 3000 public (React)
  - 27017 private (MongoDB)
- Use Django ORM for data/model work; do not write direct MongoDB schema/data scripts.

## Project Layout

- Backend: [octofit-tracker/backend](octofit-tracker/backend)
- Frontend: [octofit-tracker/frontend](octofit-tracker/frontend)
- Instruction set: [.github/instructions](.github/instructions)

## Common Commands

Run from workspace root without changing directories.

- Create backend venv:
  - python3 -m venv octofit-tracker/backend/venv
- Install backend dependencies:
  - source octofit-tracker/backend/venv/bin/activate && pip install -r octofit-tracker/backend/requirements.txt
- Run backend:
  - python octofit-tracker/backend/manage.py runserver 0.0.0.0:8000
- Run frontend:
  - npm start --prefix octofit-tracker/frontend
- Check MongoDB process:
  - ps aux | grep mongod

## Backend-Specific Reminders

- Keep ALLOWED_HOSTS compatible with Codespaces host naming.
- Convert ObjectId values to strings in serializers.
- Prefer curl when validating API endpoint behavior in this workshop.

## When Updating Agent Customizations

- Keep guidance short and executable.
- Link to existing docs instead of duplicating large sections.
- Update this file if project commands, structure, or constraints change.
