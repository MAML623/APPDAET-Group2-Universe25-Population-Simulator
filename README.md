# Universe 25 Population Simulator

**APPDAET — Python Programming | Group 2**

## Project Overview

The Universe 25 Population Simulator is a Python desktop application that simulates changes in a mouse population across multiple generations. It considers initial male and female populations, birth rates, death rates, and available resources.

The project aims to demonstrate how these factors affect population growth, decline, and survival through a simplified mathematical model.

For Progress Report 3, the project now includes an integrated graphical user interface (GUI) developed using Tkinter. Users can enter simulation settings, run simulations, compare population and resource trends in side-by-side charts, and save simulation data.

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
- **Population Visualization:** Displays population changes across generations using a green line chart.
- **Resource Visualization:** Displays remaining resources across generations using a blue line chart.
- **Side-by-Side Charts:** Places the Population Trend and Resource History charts next to each other for easier comparison.
- **Maximized GUI Window:** Opens the main application in a maximized window, providing more space for results tables and charts on the tested macOS setup.
- **Simulation Summary:** Shows final population, total births, deaths, resources, recovery information, and extinction status.
- **Data Export:** Allows users to save simulation results as CSV files.
- **Input Validation:** Rejects invalid inputs and displays appropriate error messages.
- **Automated Testing:** Includes acceptance, normal, boundary, invalid-input, and simulation-step tests.

### Planned Improvements

- Improve the graphical interface and output presentation.
- Display simulation end-state information directly on the charts.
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

Tkinter Canvas is used to display both the population trend chart and the resource history chart side by side.

## Project Structure

The repository contains the following files and folders:

- **universe25_gui.py** — Main integrated graphical application, simulation calculations, interface controls, and population and resource charts.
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

The Universe 25 Population Simulator graphical interface should appear. On the tested macOS setup, it opens maximized to provide more room for tables and charts.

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
- Population trend chart
- Resource history chart
- Simulation summary
- Multiple simulation results
- Batch simulation summary
- Extinction and recovery information

### Population and Resource Charts

The application includes two graphical charts:

**Population Trend Chart**

- Displays changes in the total mouse population across generations.
- Uses a green line to represent population changes.
- Updates automatically when users run, step through, or reset the simulation.

**Resource History Chart**

- Displays changes in remaining resources across generations.
- Uses a blue line to represent resource availability.
- Updates alongside the population chart.
- Displays a message when unlimited resources are enabled.

Both charts use Tkinter Canvas, appear side by side in the application, and are based on the simulation's recorded generation data.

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

The automated tests were also executed again after implementing the Resource History Chart and the side-by-side layout, with all 15 tests passing successfully.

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

Progress Report 3 focuses on integrating the graphical interface, simulation algorithm, visualization features, and testing components.

### Completed Developments

- Implemented the graphical user interface using Tkinter.
- Integrated simulation calculations with GUI controls.
- Added Run, Step, and Reset functionality.
- Implemented randomized deaths and random seed support.
- Added the unlimited resources option.
- Implemented multiple simulation runs.
- Added generation results and population trend visualization.
- Implemented and verified the Resource History Chart alongside the Population Trend Chart.
- Added automatic chart updates during simulation execution.
- Improved the interface by arranging the Population Trend and Resource History charts side by side.
- Updated the GUI to open in a maximized window on the tested macOS setup.
- Implemented CSV data export.
- Added system testing and verification.
- Passed all 15 automated tests.
- Successfully launched and tested the application on macOS.
- Verified population and resource trends using a 10-generation simulation.
- Uploaded universe25_gui.py and test_system_universe25.py to GitHub.
- Updated the GUI source code with the Resource History Chart.
- Maintained meaningful development commits.
- Updated README documentation to reflect the latest features and requirements.

### Resource Chart Verification

The Resource History Chart was implemented as an additional visualization feature during Progress Report 3.

The updated application was tested using the following settings:

- Initial males: 10
- Initial females: 10
- Initial resources: 200
- Generations: 10
- Birth rate: 0.5
- Death rate: 0.1
- Resource replenishment: 30
- Random seed: 42

The simulation produced the following results:

- Final population: 83
- Total births: 102
- Total deaths: 39
- Remaining resources: 17

The Population Trend Chart showed an increase in population, while the Resource History Chart showed resources increasing initially before declining as the population grew.

The results confirmed that both charts displayed the recorded simulation values. The latest interface displays the two charts side by side for easier comparison.

The updated application also passed all 15 automated tests after the layout change.

### Current Development Status

The integrated application can accept user inputs, perform population simulations, display results, visualize population and resource trends, and export simulation data.

The graphical application and automated tests are functional based on the completed verification.

Both the Population Trend Chart and Resource History Chart have been implemented, displayed side by side, and tested successfully.

Further improvements and final testing are planned before the final project defense.

## Remaining Tasks Before Final Submission

The following improvements have been identified:

1. Review the graphical interface for usability and consistency.
2. Improve how simulation end-states are displayed on the charts.
3. Review population recovery reporting.
4. Test additional simulation settings and edge cases.
5. Review the final application against the Project Specification Sheet.
6. Finalize project documentation and presentation materials.
7. Perform final integration testing before submission.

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

## Progress Report 3 — Group Contributions

The following members were assigned to the respective sections of Progress Report 3:

- **Raymond Josef Barba — Part A:** Graphical User Interface Integration
- **Mickaela Charmonde Bariñan — Part B:** Functional Integration
- **Freyja Santos — Part C:** System Testing and Debugging
- **Marc Anton Ledesma — Part D:** GitHub and Software Integration
- **Dan Jeon Cogie Ramos — Part E:** Final Development Preparation

All group members participate in project review, integration, and final presentation.

## Instructor

Engr. Bob Mathew D. Sunga, MSc.

## AI Assistance Disclosure

ChatGPT was used to assist in organizing project documentation, reviewing implementation details, and preparing README updates and technical instructions.

The group remains responsible for reviewing, implementing, understanding, testing, and verifying the Python application.
