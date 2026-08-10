# BusinessOps

A crewAI project using the classic Python annotation structure with `crew.py`.

## Running

```bash
crewai run
```

## Project Structure

```
businessops/
├── src/businessops/
│   ├── crew.py              # @CrewBase crew with agents, tasks, and tools
│   ├── main.py              # Entry point and default inputs
│   ├── config/
│   │   ├── agents.yaml      # Agent roles, goals, backstories, and tools
│   │   └── tasks.yaml       # Task descriptions, outputs, and context
│   └── tools/               # Custom tools (Python)
├── knowledge/               # Knowledge files for agents
└── pyproject.toml
```

## Customizing

- Modify `src/businessops/config/agents.yaml` to define your agents
- Modify `src/businessops/config/tasks.yaml` to define your tasks
- Modify `src/businessops/crew.py` to add logic, tools, and crew settings
- Modify `src/businessops/main.py` to change default runtime inputs

## Default Inputs

The crew expects a `{directory}` input for the document folder. The default in `main.py` resolves to the local `knowledge/` folder at the project root.
