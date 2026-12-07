import streamlit as st
import pandas as pd

from simulation_core import simulate_one, validate_inputs


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Universe 25 Population Simulator",
    page_icon="🐭",
    layout="wide"
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def initial_result(values):
    """Create the initial Generation 0 state."""

    total = values["males"] + values["females"]

    resources = (
        None if values["unlimited"]
        else values["resources"]
    )

    history = [{
        "generation": 0,
        "males": values["males"],
        "females": values["females"],
        "total": total,
        "births": 0,
        "deaths": 0,
        "resources": resources
    }]

    summary = {
        "initial_population": total,
        "final_population": total,
        "total_births": 0,
        "total_deaths": 0,
        "total_resources_supplied": resources,
        "resources_remaining": resources,
        "recovery_generation": 0 if total == 0 else None,
        "extinct": total == 0
    }

    return history, summary


def display_discussion(history, summary):
    """Explain the population and resource graph results."""

    start = summary["initial_population"]
    end = summary["final_population"]

    peak = max(
        history,
        key=lambda row: row["total"]
    )

    # Population discussion
    if summary["extinct"] and start > 0:
        st.write(
            f"**Population:** The population decreased from "
            f"{start:,} mice to zero. By the end of the "
            f"simulation, the population had become extinct."
        )

    elif end > start:
        st.write(
            f"**Population:** The population increased from "
            f"{start:,} to {end:,} mice, representing a "
            f"net increase of {end - start:,} mice."
        )

    elif end < start:
        st.write(
            f"**Population:** The population decreased from "
            f"{start:,} to {end:,} mice, representing a "
            f"net decrease of {start - end:,} mice."
        )

    else:
        st.write(
            f"**Population:** The initial and final populations "
            f"were both {start:,} mice. However, population "
            f"changes may have occurred between generations."
        )

    st.write(
        f"The highest recorded population was "
        f"**{peak['total']:,} mice during Generation "
        f"{peak['generation']}**. Throughout the simulation, "
        f"the model recorded {summary['total_births']:,} births "
        f"and {summary['total_deaths']:,} deaths."
    )

    # Resource discussion
    if summary["resources_remaining"] is None:
        st.write(
            "**Resources:** Unlimited Resources was enabled. "
            "Resource shortages did not restrict population "
            "survival or reproduction in this scenario."
        )

    else:
        first_resources = history[0]["resources"]
        final_resources = summary["resources_remaining"]

        lowest = min(
            row["resources"] for row in history
        )

        if final_resources < first_resources:
            movement = "decreased"
        elif final_resources > first_resources:
            movement = "increased"
        else:
            movement = "remained at the same level overall"

        st.write(
            f"**Resources:** Remaining resources started at "
            f"{first_resources:,} and ended at "
            f"{final_resources:,}. Overall, resources "
            f"{movement}. The lowest recorded resource "
            f"level was {lowest:,}."
        )

        st.write(
            "The resource graph reflects the balance between "
            "resource replenishment and consumption across "
            "generations."
        )

        if lowest == 0:
            st.write(
                "Resources reached zero during at least one "
                "generation. Under the simulation rules, "
                "resource shortages can restrict survival "
                "and reproduction."
            )

    # Population recovery discussion
    recovery = summary["recovery_generation"]

    if recovery is not None and start > 0:
        st.write(
            f"**Population Recovery:** The population first "
            f"returned to at least its initial size during "
            f"Generation {recovery}."
        )

    elif start > 0:
        st.write(
            "**Population Recovery:** The population did not "
            "return to its initial size during the simulated "
            "generations."
        )

    st.caption(
        "These explanations describe the results of a "
        "simplified educational population model. They "
        "should not be interpreted as predictions of "
        "real-world mouse populations."
    )


# ============================================================
# APPLICATION HEADER
# ============================================================

st.title("🐭 Universe 25 Population Simulator")

st.write(
    "An interactive simulation exploring how mouse populations "
    "change across generations based on reproduction, mortality, "
    "and available resources."
)

st.info(
    "Configure your simulation settings in the sidebar to "
    "explore how population growth, mortality, and resource "
    "availability affect the mouse population over time."
)


# ============================================================
# SIMULATION SETTINGS
# ============================================================

st.sidebar.header("Simulation Settings")

initial_males = st.sidebar.number_input(
    "Initial Males",
    min_value=0,
    value=10,
    step=1
)

initial_females = st.sidebar.number_input(
    "Initial Females",
    min_value=0,
    value=10,
    step=1
)

initial_resources = st.sidebar.number_input(
    "Initial Resources",
    min_value=0,
    value=200,
    step=1
)

generations = st.sidebar.number_input(
    "Generations",
    min_value=1,
    max_value=1000,
    value=100,
    step=1
)

birth_rate = st.sidebar.number_input(
    "Birth Rate",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.05
)

death_rate = st.sidebar.number_input(
    "Death Rate",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.05
)

resource_replenishment = st.sidebar.number_input(
    "Resource Replenishment",
    min_value=0,
    value=1,
    step=1,
    help="Resources added at the beginning of each generation."
)

random_seed = st.sidebar.number_input(
    "Random Seed",
    min_value=0,
    value=42,
    step=1,
    help="Use the same seed to reproduce simulation results."
)

unlimited_resources = st.sidebar.checkbox(
    "Unlimited Resources",
    value=False,
    help="Run the simulation without resource limitations."
)

number_of_simulations = st.sidebar.number_input(
    "Number of Simulations",
    min_value=1000,
    value=1000,
    step=100,
    help="Number of runs used in batch simulation."
)


# ============================================================
# COLLECT SIMULATION SETTINGS
# ============================================================

simulation_values = {
    "males": initial_males,
    "females": initial_females,
    "resources": initial_resources,
    "generations": generations,
    "birth_rate": birth_rate,
    "death_rate": death_rate,
    "replenishment": resource_replenishment,
    "runs": number_of_simulations,
    "seed": random_seed,
    "unlimited": unlimited_resources
}


# ============================================================
# INITIALIZE SESSION STATE
# ============================================================

if "history" not in st.session_state:

    history, summary = initial_result(
        simulation_values
    )

    st.session_state["history"] = history
    st.session_state["summary"] = summary

    st.session_state["active_values"] = (
        simulation_values.copy()
    )


# ============================================================
# SIMULATION CONTROLS
# ============================================================

st.subheader("Simulation Controls")

run_col, step_col, reset_col, batch_col = st.columns(
    [1, 1, 1, 2]
)

with run_col:
    run_clicked = st.button(
        "▶ Run",
        type="primary",
        width="stretch"
    )

with step_col:
    step_clicked = st.button(
        "⏭ Step",
        width="stretch"
    )

with reset_col:
    reset_clicked = st.button(
        "↺ Reset",
        width="stretch"
    )

with batch_col:
    batch_clicked = st.button(
        "Run 1,000+ Simulations",
        width="stretch"
    )


# ============================================================
# RUN SIMULATION
# ============================================================

if run_clicked:

    try:
        validate_inputs(simulation_values)

        history, summary = simulate_one(
            simulation_values,
            random_seed
        )

        st.session_state["history"] = history
        st.session_state["summary"] = summary

        st.session_state["active_values"] = (
            simulation_values.copy()
        )

        st.session_state["notice"] = (
            "success",
            "Simulation completed successfully."
        )

    except (ValueError, OverflowError) as error:
        st.session_state["notice"] = (
            "error",
            f"Simulation error: {error}"
        )


# ============================================================
# STEP SIMULATION
# ============================================================

elif step_clicked:

    try:
        validate_inputs(simulation_values)

        same_settings = (
            st.session_state.get("active_values")
            == simulation_values
        )

        previous_history = st.session_state.get(
            "history", []
        )

        if same_settings and previous_history:
            current_generation = (
                previous_history[-1]["generation"]
            )
        else:
            current_generation = 0

        if current_generation >= generations:
            st.session_state["notice"] = (
                "warning",
                "Generation limit reached. "
                "Press Reset to start again."
            )

        else:
            step_values = {
                **simulation_values,
                "generations": current_generation + 1
            }

            history, summary = simulate_one(
                step_values,
                random_seed
            )

            st.session_state["history"] = history
            st.session_state["summary"] = summary

            st.session_state["active_values"] = (
                simulation_values.copy()
            )

            st.session_state["notice"] = (
                "success",
                f"Advanced to Generation "
                f"{current_generation + 1}."
            )

    except (ValueError, OverflowError) as error:
        st.session_state["notice"] = (
            "error",
            f"Simulation error: {error}"
        )


# ============================================================
# RESET SIMULATION
# ============================================================

elif reset_clicked:

    history, summary = initial_result(
        simulation_values
    )

    st.session_state["history"] = history
    st.session_state["summary"] = summary

    st.session_state["active_values"] = (
        simulation_values.copy()
    )

    st.session_state["notice"] = (
        "info",
        "Simulation reset to Generation 0."
    )


# ============================================================
# RUN MULTIPLE SIMULATIONS
# ============================================================

elif batch_clicked:

    try:
        validate_inputs(simulation_values)

        batch_rows = []

        progress = st.progress(
            0,
            text="Running batch simulations..."
        )

        update_every = max(
            1,
            number_of_simulations // 20
        )

        for i in range(number_of_simulations):

            _, result = simulate_one(
                simulation_values,
                random_seed + i
            )

            batch_rows.append({
                "Run": i + 1,
                "Final Population": result["final_population"],
                "Total Births": result["total_births"],
                "Total Deaths": result["total_deaths"],
                "Recovery Generation": result["recovery_generation"],
                "Extinct": result["extinct"]
            })

            if (
                (i + 1) % update_every == 0
                or i + 1 == number_of_simulations
            ):
                progress.progress(
                    (i + 1) / number_of_simulations,
                    text=(
                        f"Completed {i + 1:,} of "
                        f"{number_of_simulations:,} simulations"
                    )
                )

        progress.empty()

        st.session_state["batch_rows"] = batch_rows

        st.session_state["batch_values"] = (
            simulation_values.copy()
        )

        st.session_state["notice"] = (
            "success",
            f"Completed {number_of_simulations:,} "
            "batch simulations."
        )

    except (ValueError, OverflowError) as error:
        st.session_state["notice"] = (
            "error",
            f"Batch simulation error: {error}"
        )


# ============================================================
# STATUS MESSAGES
# ============================================================

if "notice" in st.session_state:

    kind, message = st.session_state["notice"]

    if kind == "success":
        st.success(message)

    elif kind == "warning":
        st.warning(message)

    elif kind == "error":
        st.error(message)

    else:
        st.info(message)


if st.session_state.get("active_values") != simulation_values:

    st.warning(
        "Some simulation inputs have changed since the last "
        "single simulation. Use Run, Step, or Reset to update "
        "the results below."
    )


# ============================================================
# LOAD CURRENT RESULTS
# ============================================================

history = st.session_state["history"]
summary = st.session_state["summary"]


# ============================================================
# SIMULATION SUMMARY
# ============================================================

st.subheader("Simulation Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Initial Population",
    f"{summary['initial_population']:,}"
)

col2.metric(
    "Final Population",
    f"{summary['final_population']:,}"
)

population_change = (
    summary["final_population"]
    - summary["initial_population"]
)

col3.metric(
    "Population Change",
    f"{population_change:+,}"
)


col4, col5, col6, col7 = st.columns(4)

col4.metric(
    "Total Births",
    f"{summary['total_births']:,}"
)

col5.metric(
    "Total Deaths",
    f"{summary['total_deaths']:,}"
)

supplied = summary["total_resources_supplied"]

col6.metric(
    "Total Resources Supplied",
    "Unlimited" if supplied is None else f"{supplied:,}"
)

remaining = summary["resources_remaining"]

col7.metric(
    "Resources Remaining",
    "Unlimited" if remaining is None else f"{remaining:,}"
)


recovery = summary["recovery_generation"]

recovery_text = (
    recovery if recovery is not None
    else "Not reached"
)

st.caption(
    f"Current Generation: {history[-1]['generation']} / "
    f"{st.session_state['active_values']['generations']} | "
    f"Extinct: {'Yes' if summary['extinct'] else 'No'} | "
    f"Population Recovery Generation: {recovery_text}"
)


# ============================================================
# POPULATION AND RESOURCE CHARTS
# ============================================================

st.subheader("Population and Resource Trends")

if len(history) < 2:

    st.info(
        "Only Generation 0 is available. "
        "Click Run or Step to generate population "
        "and resource trends."
    )

else:

    population_data = pd.DataFrame([
        {
            "Generation": row["generation"],
            "Total Population": row["total"],
            "Males": row["males"],
            "Females": row["females"]
        }
        for row in history
    ])

    chart_left, chart_right = st.columns(2)

    with chart_left:

        st.markdown("**Population Trend**")

        st.line_chart(
            population_data,
            x="Generation",
            y=[
                "Total Population",
                "Males",
                "Females"
            ],
            x_label="Generation",
            y_label="Number of Mice",
            height=320
        )

    with chart_right:

        st.markdown("**Resource Trend**")

        if summary["resources_remaining"] is None:

            st.info(
                "Resource history is not applicable "
                "when Unlimited Resources is enabled."
            )

        else:

            resource_data = pd.DataFrame([
                {
                    "Generation": row["generation"],
                    "Resources Remaining": row["resources"]
                }
                for row in history
            ])

            st.line_chart(
                resource_data,
                x="Generation",
                y="Resources Remaining",
                x_label="Generation",
                y_label="Resource Units",
                height=320
            )


    # ========================================================
    # AUTOMATIC GRAPH DISCUSSION
    # ========================================================

    st.subheader("Summary and Discussion of Graphs")

    display_discussion(
        history,
        summary
    )


# ============================================================
# GENERATION RESULTS TABLE
# ============================================================

st.subheader("Generation-by-Generation Results")

generation_table = pd.DataFrame([
    {
        "Generation": row["generation"],
        "Males": row["males"],
        "Females": row["females"],
        "Total": row["total"],
        "Births": row["births"],
        "Deaths": row["deaths"],
        "Resources": (
            "Unlimited"
            if row["resources"] is None
            else row["resources"]
        )
    }
    for row in history
])

st.dataframe(
    generation_table,
    hide_index=True,
    width="stretch"
)


# ============================================================
# EXPORT GENERATION RESULTS
# ============================================================

st.download_button(
    "⬇ Download Generation Results (CSV)",
    data=generation_table.to_csv(
        index=False
    ).encode("utf-8"),
    file_name="universe25_generations.csv",
    mime="text/csv",
    on_click="ignore"
)


# ============================================================
# MULTIPLE SIMULATION RESULTS
# ============================================================

st.subheader("Multiple Simulation Results")

if "batch_rows" not in st.session_state:

    st.info(
        "Click 'Run 1,000+ Simulations' to compare "
        "the results of multiple simulation runs."
    )

else:

    if (
        st.session_state.get("batch_values")
        != simulation_values
    ):
        st.warning(
            "These batch results were generated using "
            "previous simulation settings."
        )

    batch_data = pd.DataFrame(
        st.session_state["batch_rows"]
    )

    final_populations = batch_data["Final Population"]

    extinction_count = int(
        batch_data["Extinct"].sum()
    )

    recovered_count = int(
        batch_data["Recovery Generation"].notna().sum()
    )

    batch_col1, batch_col2, batch_col3, batch_col4 = (
        st.columns(4)
    )

    batch_col1.metric(
        "Simulations",
        f"{len(batch_data):,}"
    )

    batch_col2.metric(
        "Average Final Population",
        f"{final_populations.mean():,.2f}"
    )

    batch_col3.metric(
        "Extinction Rate",
        f"{extinction_count / len(batch_data):.1%}"
    )

    batch_col4.metric(
        "Recovery Rate",
        f"{recovered_count / len(batch_data):.1%}"
    )

    st.caption(
        f"Lowest Final Population: "
        f"{final_populations.min():,} | "
        f"Highest Final Population: "
        f"{final_populations.max():,}"
    )

    st.dataframe(
        batch_data,
        hide_index=True,
        width="stretch"
    )


    # ========================================================
    # EXPORT BATCH RESULTS
    # ========================================================

    st.download_button(
        "⬇ Download Batch Results (CSV)",
        data=batch_data.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="universe25_batch_results.csv",
        mime="text/csv",
        on_click="ignore"
    )


# ============================================================
# APPLICATION FOOTER
# ============================================================

st.divider()

st.caption(
    "Universe 25 Population Simulator | APPDAET Group 2 | "
    "Educational simulation based on simplified population "
    "and resource assumptions."
)
