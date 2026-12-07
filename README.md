# Universe 25 Population Simulator

**APPDAET — Python Programming | Group 2**

**Live Web Application:** https://universe25-group2-btis1-simulator.streamlit.app

## Project Overview

The Universe 25 Population Simulator is a Python application that simulates changes in a mouse population across multiple generations. It considers initial male and female populations, reproduction rates, mortality rates, and available resources.

The project aims to demonstrate how these factors affect population growth, decline, and survival through a simplified mathematical model.

The project was originally developed as a command-line prototype during Progress Report 2 and later expanded into a Tkinter desktop application during Progress Report 3.

Following the final project evaluation, the group received recommendations to develop a web-based version, improve the user interface, and include summaries and discussions of the simulation graphs.

The project now includes a publicly deployed Streamlit web application that allows users to configure simulation settings, run simulations, analyze population and resource trends, view automatically generated graph explanations, and download simulation results.

Both the original desktop application and the new web-based application are retained in the project.

## Project Features

### Web-Based Application

The Streamlit web application includes the following features:

- **Web-Based Interface:** Provides an interactive application accessible through a web browser.
- **Scenario Setup:** Allows users to configure initial male and female populations, resources, generations, birth rates, and death rates.
- **Population Simulation:** Calculates births, randomized deaths, and changes in population across generations.
- **Resource Management:** Handles resource replenishment, consumption, and shortages.
- **Unlimited Resources:** Allows simulations without resource limitations.
- **Simulation Controls:** Provides Run, Step, and Reset buttons.
- **Multiple Simulations:** Supports running at least 1,000 simulations per scenario.
- **Random Seed:** Allows reproducible simulation results using a specified seed.
- **Generation Reports:** Displays male population, female population, total population, births, deaths, and resources for each generation.
- **Population Visualization:** Displays total population, male population, and female population trends using a line chart.
- **Resource Visualization:** Displays resource availability across generations using a separate line chart.
- **Side-by-Side Charts:** Presents population and resource trends next to each other for easier comparison.
- **Graph Summary and Discussion:** Automatically generates explanations of population growth, decline, extinction, recovery, and resource changes.
- **Simulation Summary:** Displays initial population, final population, population change, total births, total deaths, and resource information.
- **Batch Simulation Summary:** Displays average final population, extinction rate, recovery rate, and population ranges across multiple simulations.
- **CSV Export:** Allows users to download generation reports and batch simulation results.
- **Input Validation:** Rejects invalid simulation values and displays appropriate messages.
- **Session Management:** Preserves simulation results while users interact with the web application.

### Original Desktop Application

The Tkinter desktop version remains available and includes:

- Graphical interface developed using Tkinter
- Population and resource simulation
- Run, Step, and Reset functionality
- Multiple simulation scenarios
- Random seed and unlimited resources options
- Generation-by-generation reporting
- Population and resource history charts
- Side-by-side chart presentation
- CSV data export
- Input validation
- Automated system testing

The desktop application remains part of the repository for documentation, comparison, and reference.

## Simulation Algorithm

The application uses a generation-based population simulation algorithm.

The simulation begins at Generation 0 using the initial population and resources entered by the user.

For each following generation, the program:

1. Applies resource replenishment when resources are limited.
2. Calculates randomized deaths based on the mortality rate.
3. Applies additional deaths when resources are insufficient.
4. Deducts resources consumed by surviving mice.
5. Calculates possible births based on the surviving male and female populations.
6. Limits births according to available resources.
7. Distributes newborn mice between male and female populations.
8. Updates population and resource values.
9. Records the results for the generation.

The model follows these rules:

- New Population = Previous Population + Births - Deaths
- Total Population = Male Population + Female Population
- Population and resources cannot become negative.
- Reproduction requires both male and female mice.
- Births cannot exceed available resources when resource limitations are enabled.

The application supports up to 1,000 generations.

Random seeds are used to reproduce simulation outcomes under the same settings and compatible execution environment.

### Simulation Core

The web application uses `simulation_core.py` to handle population calculations independently of the user interface.

This module includes functions for:

- Resource shortage management
- Randomized death calculations
- Birth calculations
- Generation advancement
- Simulation input validation
- Complete simulation execution
- Generation history and final summary generation

Separating the computational logic from the interface allows the existing algorithm to be reused in the web application without depending on Tkinter.

## Technologies and Development Tools

- **Programming Language:** Python 3.12 or newer
- **Development Environments:** Visual Studio Code and PyCharm
- **Web Application Framework:** Streamlit
- **Web Data Handling:** Pandas
- **Desktop Graphical Interface:** Tkinter
- **Desktop Data Visualization:** Tkinter Canvas
- **Web Data Visualization:** Streamlit charts
- **Additional Python Libraries:** csv, math, random, and unittest
- **Version Control:** Git and GitHub
- **Web Hosting:** Streamlit Community Cloud (deployed)

Python 3.12 or newer is required because the simulation uses `random.binomialvariate()`.

The web application requires Streamlit and Pandas, which are listed in `requirements.txt`.

The original Tkinter application uses Python's standard-library modules and does not require the web application's third-party packages.

## Project Structure

The repository contains the following important files and folders:

- **streamlit_app.py** — Main Streamlit web application, including simulation inputs, controls, charts, summaries, and CSV exports.
- **simulation_core.py** — Population simulation algorithm used by the web application.
- **requirements.txt** — Python dependencies required by the web application.
- **universe25_gui.py** — Original Tkinter desktop application and integrated simulation logic.
- **model.py** — Population simulation calculations developed during Progress Report 2.
- **prototype.py** — Command-line functional prototype from Progress Report 2.
- **main.py** — Initial application entry point.
- **validation.py** — Initial input validation module.
- **state.py** — Initial simulation state management module.
- **gui.py** — Initial graphical interface module.
- **tests/** — Automated system tests and related testing documentation.
- **docs/** — Project planning, progress reports, and other documentation.
- **README.md** — Project overview, instructions, features, and development progress.
- **.gitignore** — Excludes unnecessary local and generated files from version control.

The Streamlit application is launched using `streamlit_app.py`.

The original Tkinter application is launched using `universe25_gui.py`.

## System Requirements

For the web application:

- Python 3.12 or newer
- Internet browser
- Streamlit and Pandas
- Windows or macOS for local development
- Internet connection to access the public web application

For the original desktop application:

- Python 3.12 or newer
- Tkinter support
- Windows or macOS
- Python-compatible development environment

The applications were developed and tested locally on macOS.

No external datasets are required.

## How to Run the Web Application

### Step 1 — Download the Repository

Download or clone the GitHub repository:

https://github.com/MAML623/APPDAET-Group2-Universe25-Population-Simulator

The deployed web application is hosted from the `APPDAET-FINAL` branch.

Use the branch containing `streamlit_app.py`, `simulation_core.py`, and `requirements.txt`.

### Step 2 — Open the Project

Open the project folder in Visual Studio Code or another Python-compatible development environment.

### Step 3 — Create a Virtual Environment

For macOS:

```bash
python3 -m venv .venv
```

For Windows:

```bash
python -m venv .venv
```

### Step 4 — Activate the Virtual Environment

For macOS:

```bash
source .venv/bin/activate
```

For Windows Command Prompt:

```bat
.venv\Scripts\activate
```

### Step 5 — Install Dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

This installs the required Streamlit and Pandas libraries.

### Step 6 — Launch the Web Application

Run:

```bash
python -m streamlit run streamlit_app.py
```

The application should open in a web browser.

The default local address is:

http://localhost:8501

This address is for local development. To use the deployed application without installing Python, visit https://universe25-group2-btis1-simulator.streamlit.app.

### Step 7 — Configure Simulation Settings

Users can configure:

- Initial males
- Initial females
- Initial resources
- Generations (1–1,000)
- Birth rate (0–1)
- Death rate (0–1)
- Resource replenishment
- Random seed
- Unlimited Resources
- Number of simulations (minimum 1,000)

### Step 8 — Use Simulation Controls

- **Run:** Executes the complete simulation using the selected settings.
- **Step:** Advances the simulation by one generation.
- **Reset:** Returns the simulation results to Generation 0.
- **Run 1,000+ Simulations:** Executes multiple simulations and displays comparative statistics.

### Step 9 — View Results

The application displays:

- Initial and final population
- Population change
- Total births and deaths
- Total resources supplied
- Remaining resources
- Extinction status
- Population recovery generation
- Generation-by-generation results
- Population and resource charts
- Automatic graph discussions
- Multiple simulation results
- Batch simulation statistics

### Step 10 — Export Data

Users can download:

- Generation Results CSV
- Batch Simulation Results CSV

The downloaded files can be opened in spreadsheet applications for further analysis.

## How to Run the Original Desktop Application

The original Tkinter application is still available.

From the project directory, run:

For macOS:

```bash
python3 universe25_gui.py
```

For Windows:

```bash
python universe25_gui.py
```

The desktop graphical interface should open.

Users can configure simulation settings, execute scenarios, view results, and export simulation data.

## Population and Resource Visualization

### Population Trend Chart

The population chart displays:

- Total population
- Male population
- Female population
- Population changes across generations

The graph updates when users run or step through a simulation.

The chart allows users to observe whether the simulated population increases, decreases, stabilizes, or reaches extinction.

### Resource Trend Chart

The resource chart displays remaining resources across generations.

It illustrates how resource replenishment and consumption affect resource availability during the simulation.

When Unlimited Resources is enabled, the web application displays a message indicating that the resource history chart is not applicable.

### Summary and Discussion of Graphs

Following the instructor's recommendations, the web application includes automatically generated explanations for the simulation graphs.

The discussion identifies:

- Initial and final population
- Net population increase or decrease
- Highest population and the generation in which it occurred
- Total births and deaths
- Resource availability changes
- Lowest recorded resource level
- Population recovery information
- Extinction status where applicable

The explanations are generated using predefined rules and actual simulation results.

The graph discussions are intended to help users interpret the output of the simplified population model.

## Multiple Simulation Analysis

The web application supports batch simulation runs.

Users can run at least 1,000 simulations using the selected settings.

The application uses different random seeds for individual runs, allowing users to observe varying simulation outcomes.

The batch summary includes:

- Number of simulations
- Average final population
- Extinction rate
- Recovery rate
- Lowest final population
- Highest final population
- Individual simulation results

Batch results can also be exported as a CSV file.

## System Testing and Verification

The project uses Python's built-in unittest framework.

### How to Run the Automated Tests

From the project directory, run:

```bash
python -m unittest discover -s tests -p "test_system_universe25.py" -v
```

### Automated Test Coverage

The existing system test suite includes:

- 5 acceptance tests
- 3 normal tests
- 2 boundary tests
- 4 invalid-input tests
- 1 simulation-step test

**Total: 15 automated tests**

All 15 existing automated tests passed during the final revision verification.

These tests cover the original simulation implementation, including population calculations, resource constraints, random deaths, reproducibility, input validation, and generation consistency.

The new Streamlit interface was also checked manually. The existing automated suite does not constitute full automated coverage of the web interface.

### Simulation Core Verification

The web application's simulation core was compared against the original desktop simulation implementation using identical settings and a fixed random seed.

The comparison produced matching results.

The web application was also tested using the verified simulation scenario described below.

## Verified Simulation Scenario

The following settings were used during testing:

| Setting | Value |
|---|---:|
| Initial Males | 10 |
| Initial Females | 10 |
| Initial Resources | 200 |
| Generations | 10 |
| Birth Rate | 0.5 |
| Death Rate | 0.1 |
| Resource Replenishment | 30 |
| Random Seed | 42 |
| Unlimited Resources | Disabled |

The simulation produced:

| Result | Value |
|---|---:|
| Initial Population | 20 |
| Final Population | 83 |
| Total Births | 102 |
| Total Deaths | 39 |
| Total Resources Supplied | 500 |
| Resources Remaining | 17 |
| Population Recovery Generation | 1 |
| Extinct | No |

The results satisfy the population accounting formula:

20 + 102 - 39 = 83

The Population Trend Chart showed an overall increase in population.

The Resource Trend Chart showed resources increasing initially before decreasing as the population grew and resource consumption increased.

The web application generated a written discussion explaining these changes.

### Step and Reset Verification

The Step and Reset controls were tested using the same scenario.

After Reset, the simulation returned to Generation 0.

The first Step produced:

- Generation: 1
- Population: 24
- Total births: 5
- Total deaths: 1
- Resources remaining: 206

The second Step produced:

- Generation: 2
- Population: 26
- Total births: 10
- Total deaths: 4
- Resources remaining: 210

Both results were consistent with the full simulation.

### Batch Simulation Verification

A batch of 1,000 simulations was executed using the verified scenario.

The results included:

- Simulations: 1,000
- Average final population: 67.15
- Extinction rate: 0.0%
- Recovery rate: 100.0%
- Lowest final population: 22
- Highest final population: 97

These values describe the tested batch and may change with different simulation settings or random seeds.

### CSV Export Verification

The application successfully generated:

- `universe25_generations.csv`
- `universe25_batch_results.csv`

The exported generation results and batch data were checked against the corresponding results displayed in the web application.

### Unlimited Resources Verification

The Unlimited Resources option was tested.

The application:

- Executed the simulation successfully.
- Displayed Unlimited for resource-related summary values.
- Omitted the resource history graph.
- Displayed an explanation that resource history was not applicable.
- Continued displaying population trends and generation results.

## Progress Report 1 — Project Foundation

Progress Report 1 focused on preparing the project for development.

Completed activities:

- Project understanding and scope
- Algorithm design and program decomposition
- Development environment preparation
- GitHub repository initialization
- Project management and development timeline
- Initial Python project structure
- Project documentation

## Progress Report 2 — Functional Prototype

Progress Report 2 focused on implementing the population simulation algorithm and command-line prototype.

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

Progress Report 3 focused on graphical interface integration, simulation functionality, visualization, and system testing.

Completed developments:

- Implemented the Tkinter graphical interface.
- Integrated simulation calculations with GUI controls.
- Added Run, Step, and Reset functionality.
- Implemented randomized deaths and random seed support.
- Added the unlimited resources option.
- Implemented multiple simulation runs.
- Added generation results and population visualization.
- Added the Resource History Chart.
- Displayed population and resource charts side by side.
- Improved the desktop interface layout.
- Updated the GUI to open in a maximized window on the tested macOS setup.
- Implemented CSV data export.
- Added and executed automated system tests.
- Passed all 15 automated tests.
- Tested and verified the integrated application on macOS.
- Maintained GitHub commits and project documentation.

## Final Project Revisions — Web Application

Following the instructor's project evaluation, the group received the following recommendations:

1. Develop a web-based version of the application.
2. Add summaries and discussions of the simulation graphs.
3. Improve the application's user interface.

### Completed Final Developments

- Created the Streamlit web application.
- Separated the simulation logic into simulation_core.py.
- Reused and verified the existing population calculations.
- Added all simulation input settings to the web interface.
- Implemented Run, Step, and Reset controls.
- Implemented batch simulations.
- Added population and resource trend charts.
- Added a summary dashboard.
- Implemented automatic graph discussions.
- Added generation-by-generation results.
- Added CSV download functionality.
- Verified unlimited resource scenarios.
- Verified results against the desktop application.
- Passed the existing 15 automated system tests.
- Checked Python syntax for the new application files.
- Created requirements.txt for deployment.
- Published the web application using Streamlit Community Cloud on Python 3.12.
- Verified the deployed application using the 10-generation test scenario.

### Current Development Status

The Streamlit web application is functional, deployed, and accessible through a public Streamlit Community Cloud URL. The local and hosted versions have both been tested with the verified 10-generation scenario.

The application supports population simulations, visualizations, automated graph discussions, multiple simulation results, and CSV exports. The hosted test produced a final population of 83 mice, 102 births, 39 deaths, and 17 remaining resources with the documented settings and seed.

### Final Handover Tasks

- Commit and push this final README deployment update to the `APPDAET-FINAL` branch.
- Share the public website link with group members and the instructor.
- Confirm that a group member can open and run the hosted app from another browser or device.
- Conduct any additional refinements required for final submission.

## Web Deployment

The web application has been deployed using Streamlit Community Cloud with these settings:

- **GitHub repository:** https://github.com/MAML623/APPDAET-Group2-Universe25-Population-Simulator
- **Deployment branch:** `APPDAET-FINAL`
- **Main application file:** `streamlit_app.py`
- **Dependencies:** `requirements.txt`
- **Python version:** 3.12
- **Hosting platform:** Streamlit Community Cloud

### Deployment Status

**Local web application:** Implemented and tested.

**Public deployment:** Successfully deployed.

**Live website:** https://universe25-group2-btis1-simulator.streamlit.app

**Hosted simulation verification:** Passed the documented 10-generation scenario (initial population 20, final population 83, births 102, deaths 39, and resources remaining 17). The population and resource charts and their accompanying discussions displayed correctly.

The public URL allows users to access the simulator in a browser without installing Python locally. Further independent access testing by group members can be completed during final handover.

## Project Limitations

The Universe 25 Population Simulator uses a simplified, assumption-driven mathematical population model for educational purposes.

It does not scientifically reproduce the historical Universe 25 experiment or simulate detailed mouse behaviors and social interactions.

The simulator does not incorporate every real-world ecological or behavioral factor that affects animal populations.

Population outcomes depend on the selected simulation parameters and implemented rules.

When unlimited resources are enabled, high birth rates and low death rates may produce unrealistically large population values.

The automatically generated graph discussions are rule-based explanations of simulated results rather than scientific conclusions.

The application is intended for educational simulation and should not be used to predict actual animal population behavior.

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

ChatGPT was used to assist in project planning, organizing documentation, reviewing implementation details, preparing code suggestions, troubleshooting, and updating the README and technical instructions.

The group remains responsible for reviewing, implementing, understanding, testing, and verifying the Python application and its outputs.
