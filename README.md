# Universe 25 Population Simulator

**APPDAET — Python Programming | Group 2**

## Project Overview

The Universe 25 Population Simulator is a Python desktop application that simulates changes in a mouse population across multiple generations. It considers initial male and female populations, birth rates, death rates, and available resources.

The project aims to demonstrate how these factors affect population growth, decline, and survival through a simplified mathematical model.

For Progress Report 3, the project now includes an integrated graphical user interface (GUI) developed using Tkinter. Users can enter simulation settings, run simulations, view results through tables and charts, and save simulation data.

## Project Features

### Implemented Features (Progress Report 3)

- **Graphical User Interface:** Provides an interactive desktop application using Tkinter.
- **Scenario Setup:** Allows users to enter initial male and female populations, resources, and simulation settings.
- **Population Simulation:** Calculates births, randomized deaths, and population changes across generations.
- **Resource Management:** Handles resource consumption, replenishment, and shortages.
- **Unlimited Resources:** Allows simulations without resource limitations.
- **Simulation Controls:** Includes Run, Step, and Reset buttons.
- **Multiple Simulations:** Supports running at least 1,000 simulations per scenario.
- **Random Seed:** Allows reproducible simulation results using the same seed.
- **Generation Reports:** Displays population counts, births, deaths, and resources for each generation.
- **Population Visualization:** Displays population changes using a graphical chart.
- **Simulation Summary:** Shows final population, total births, deaths, resources, recovery information, and extinction status.
- **Data Export:** Allows users to save simulation results as CSV files.
- **Input Validation:** Rejects invalid inputs and displays appropriate error messages.
- **Automated Testing:** Includes acceptance, normal, boundary, invalid-input, and simulation-step tests.

### Planned Improvements

- Add a resource history chart.
- Improve the graphical interface and output presentation.
- Display simulation end-state information directly on the chart.
- Review and refine population recovery reporting.
- Conduct additional testing and debugging before the final defense.

## Simulation Algorithm

The application uses a generation-based population simulation algorithm.

The simulation begins at Generation 0 using the initial population and resources entered by the user.

For each following generation, the program:

1. Applies resource replenishment when resources are limited.
2. Calculates randomized deaths based on the death rate.
3. Applies additional deaths when resources are insufficient.
4. Deducts resources consumed by surviving mice.
5. Calculates births based on the surviving population.
6. Limits births according to available resources.
7. Distributes newborn mice between males and females.
8. Updates the population and resource values.
9. Records the results for the generation.

The simulation follows these rules:

- New Population = Previous Population + Births - Deaths
- Total Population = Male Population + Female Population
- Population and resource values cannot become negative.
- Reproduction requires both male and female mice.
- Births cannot exceed available resources when resource limits are enabled.

The application supports up to 1,000 generations and uses random seeds to reproduce simulation outcomes.

## Technologies and Development Tools

- **Programming Language:** Python 3.12 or newer
- **Development Environments:** PyCharm and Visual Studio Code
- **Graphical User Interface:** Tkinter
- **Data Visualization:** Tkinter Canvas
- **Python Libraries:** csv, math, random, tkinter, and unittest
- **Version Control:** Git and GitHub

The current application uses Python's standard library and does not require additional third-party packages.

## Project Structure

The repository contains the following files and folders:

- **universe25_gui.py** — Main integrated graphical application, simulation calculations, and interface controls.
- **model.py** — Population simulation calculations developed during Progress Report 2.
- **prototype.py** — Command-line functional prototype from Progress Report 2.
- **main.py** — Initial application entry point created during project setup.
- **validation.py** — Initial validation module.
- **state.py** — Initial simulation state management module.
- **gui.py** — Initial graphical interface module.
- **tests/** — Contains automated testing files, including test_system_universe25.py.
- **docs/** — Contains project documentation and progress reports.
- **README.md** — Provides project information and instructions.
- **.gitignore** — Excludes unnecessary Python-generated files from Git.

The current Progress Report 3 graphical application is launched using universe25_gui.py.

## System Requirements

- Python 3.12 or newer
- Windows or macOS
- Tkinter support
- Visual Studio Code, PyCharm, or another Python-compatible editor

The application was successfully launched and tested on macOS using Python 3.14.10.

No external datasets are required.

## How to Run the Application

### Step 1 — Download the Repository

Download or clone the GitHub repository:

https://github.com/MAML623/APPDAET-Group2-Universe25-Population-Simulator

### Step 2 — Open the Project

Open the downloaded project folder in Visual Studio Code or PyCharm.

### Step 3 — Run the Application

Open the terminal in the project folder.

For macOS:

```bash
python3 universe25_gui.py
```

For Windows:

```bash
python universe25_gui.py
```

The Universe 25 Population Simulator graphical interface should appear.

### Step 4 — Enter Simulation Settings

Users can configure:

- Initial male and female populations
- Initial resources
- Number of generations (1–1,000)
- Birth rate (0–1)
- Death rate (0–1)
- Resource replenishment
- Number of simulations (minimum 1,000)
- Random seed
- Unlimited resource option

### Step 5 — Use the Simulation Controls

- **Run:** Executes the simulation using the selected settings.
- **Step:** Advances the simulation by one generation.
- **Reset:** Returns the simulation to Generation 0.
- **Run 1,000+ Simulations:** Executes multiple simulations and displays statistical results.
- **Save Simulation Data:** Exports simulation results to a CSV file.

### Step 6 — View the Results

The application displays:

- Generation-by-generation results table
- Population trend graph
- Simulation summary
- Multiple simulation results
- Batch simulation summary
- Extinction and recovery information

## How to Run the Automated Tests

The project uses Python's built-in unittest framework.

From the main project directory, run:

```bash
python3 -m unittest discover -s tests -p "test_system_universe25.py" -v
```

On Windows, use `python` instead of `python3` if necessary.

### Test Coverage

The automated tests include:

- 5 acceptance tests
- 3 normal tests
- 2 boundary tests
- 4 invalid-input tests
- 1 simulation-step test

**Total: 15 automated tests**

All 15 tests passed during Progress Report 3 verification on macOS.

The tests verify population calculations, resource constraints, randomized deaths, reproducibility, input validation, and generation consistency.

## Progress Report 1 — Project Foundation

Progress Report 1 focused on preparing the project.

Completed activities:

- Project understanding and scope
- Algorithm design and program decomposition
- Development environment preparation
- GitHub repository initialization
- Project management and development timeline
- Initial Python project structure
- Project documentation

## Progress Report 2 — Functional Prototype

Progress Report 2 focused on implementing the simulation algorithm and command-line prototype.

Completed activities:

- Implemented population and resource calculations.
- Created model.py and prototype.py.
- Added predefined and custom simulation scenarios.
- Implemented input validation.
- Displayed generation-by-generation reports.
- Conducted initial testing and verification.
- Uploaded the functional prototype to GitHub.
- Updated the README with prototype instructions.

## Progress Report 3 — Application Integration

Progress Report 3 focuses on integrating the graphical interface, simulation algorithm, and testing components.

### Completed Developments

- Implemented the graphical user interface using Tkinter.
- Integrated simulation calculations with GUI controls.
- Added Run, Step, and Reset functionality.
- Implemented randomized deaths and random seed support.
- Added the unlimited resources option.
- Implemented multiple simulation runs.
- Added generation results and population trend visualization.
- Implemented CSV data export.
- Added system testing and verification.
- Passed all 15 automated tests.
- Successfully launched and tested the application on macOS.
- Uploaded universe25_gui.py and test_system_universe25.py to GitHub.
- Maintained meaningful development commits.

### Current Development Status

The integrated application can accept user inputs, perform population simulations, display results, and export simulation data.

The graphical application and automated tests are functional based on the completed verification.

Further improvements and final testing are planned before the final project defense.

## Remaining Tasks Before Final Submission

The following improvements have been identified:

1. Review the graphical interface for usability and consistency.
2. Add a resource history chart if required by the project specification.
3. Improve how simulation end-states are displayed.
4. Review population recovery reporting.
5. Test additional simulation settings and edge cases.
6. Review the final application against the Project Specification Sheet.
7. Finalize project documentation and presentation materials.
8. Perform final integration testing before submission.

## Project Limitations

The Universe 25 Population Simulator uses a simplified population model for educational purposes.

It does not scientifically reproduce the historical Universe 25 experiment or simulate detailed mouse behavior and social interactions.

Population outcomes depend on the selected parameters and assumptions.

When unlimited resources are enabled, high birth rates and low death rates may produce unrealistically large populations.

The results should therefore be interpreted as simulated outcomes rather than real-world predictions.

## Group Members

**APPDAET — Group 2**

1. BARBA, RAYMOND JOSEF
2. BARIÑAN, MICKAELA CHARMONDE
3. LEDESMA, MARC ANTON
4. RAMOS, DAN JEON COGIE
5. SANTOS, FREYJA

## Project Responsibilities

- **Freyja Santos — Project Leader:** Project coordination, planning, and deadlines.
- **Dan Jeon Cogie Ramos — GUI Programmer:** Graphical user interface and application controls.
- **Marc Anton Ledesma — Simulation Programmer:** Computational development and GitHub integration.
- **Mickaela Charmonde Bariñan — Graphs and Reports:** Visualization, graphs, and reporting.
- **Raymond Josef Barba — Testing and Documentation:** Testing, verification, and documentation.

These are the documented project responsibilities. Actual development contributions should also be reviewed against the group's work and GitHub commit history.

All group members participate in project review, integration, and final presentation.

## Instructor

Engr. Bob Mathew D. Sunga, MSc.

## AI Assistance Disclosure

ChatGPT was used to assist in organizing project documentation, reviewing implementation details, and preparing README updates and technical instructions.

The group remains responsible for reviewing, implementing, understanding, testing, and verifying the Python application.
