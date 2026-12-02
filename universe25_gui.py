import csv
import math
import random
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


def apply_resource_shortage(males, females, resources):
    total = males + females
    if total <= resources:
        return males, females
    if resources <= 0:
        return 0, 0

    male_exact = resources * males / total
    female_exact = resources * females / total

    male_survivors = int(male_exact)
    female_survivors = int(female_exact)

    remaining = resources - male_survivors - female_survivors

    if remaining:
        if male_exact - male_survivors >= female_exact - female_survivors:
            male_survivors += 1
        else:
            female_survivors += 1

    return male_survivors, female_survivors


def calculate_deaths(population, death_rate, rng):
    return rng.binomialvariate(population, death_rate)


def round_population(value):
    return int(value + 0.5)


def calculate_births(males, females, birth_rate, available_resources):
    if males <= 0 or females <= 0:
        return 0

    births = round_population(females * birth_rate)

    if available_resources is not None:
        births = min(births, available_resources)

    return max(0, births)


def advance_generation(state, birth_rate, death_rate, replenishment, unlimited, rng):
    resources = state["resources"]

    if not unlimited:
        resources += replenishment

    male_deaths = calculate_deaths(state["males"], death_rate, rng)
    female_deaths = calculate_deaths(state["females"], death_rate, rng)

    males = state["males"] - male_deaths
    females = state["females"] - female_deaths
    deaths = male_deaths + female_deaths

    if not unlimited:
        males, females = apply_resource_shortage(males, females, resources)

        deaths += (
            state["males"] - male_deaths
            + state["females"] - female_deaths
            - males - females
        )

        resources -= males + females

        births = calculate_births(
            males,
            females,
            birth_rate,
            resources
        )

        resources -= births

    else:
        births = calculate_births(
            males,
            females,
            birth_rate,
            None
        )

    new_males = births // 2
    new_females = births - new_males

    males += new_males
    females += new_females

    return {
        "generation": state["generation"] + 1,
        "males": males,
        "females": females,
        "total": males + females,
        "births": births,
        "deaths": deaths,
        "resources": None if unlimited else max(0, resources)
    }


def validate_inputs(values):
    for key in (
        "males", "females", "resources",
        "generations", "replenishment", "runs", "seed"
    ):
        if type(values[key]) is not int or values[key] < 0:
            raise ValueError(
                "Population, resources, generations, runs, "
                "replenishment, and seed must be nonnegative whole numbers."
            )

    if not 1 <= values["generations"] <= 1000:
        raise ValueError("Generations must be between 1 and 1,000.")

    if values["runs"] < 1000:
        raise ValueError("Enter at least 1,000 simulations per scenario.")

    for key in ("birth_rate", "death_rate"):
        if not math.isfinite(values[key]) or not 0 <= values[key] <= 1:
            raise ValueError(
                "Birth rate and death rate must be between 0 and 1."
            )


def simulate_one(values, seed):
    rng = random.Random(seed)

    state = {
        "generation": 0,
        "males": values["males"],
        "females": values["females"],
        "total": values["males"] + values["females"],
        "births": 0,
        "deaths": 0,
        "resources": None if values["unlimited"] else values["resources"]
    }

    history = [state.copy()]
    initial_total = state["total"]
    recovery_generation = 0 if initial_total == 0 else None

    total_resources_supplied = (
        None if values["unlimited"] else values["resources"]
    )

    for generation in range(values["generations"]):
        state = advance_generation(
            state,
            values["birth_rate"],
            values["death_rate"],
            values["replenishment"],
            values["unlimited"],
            rng
        )

        if not values["unlimited"]:
            total_resources_supplied += values["replenishment"]

        if recovery_generation is None and state["total"] >= initial_total:
            recovery_generation = state["generation"]

        history.append(state.copy())

    summary = {
        "initial_population": initial_total,
        "final_population": state["total"],
        "total_births": sum(row["births"] for row in history),
        "total_deaths": sum(row["deaths"] for row in history),
        "total_resources_supplied": total_resources_supplied,
        "resources_remaining": state["resources"],
        "recovery_generation": recovery_generation,
        "extinct": state["total"] == 0
    }

    return history, summary


class Universe25App:

    def __init__(self, root):
        self.root = root
        root.title("Universe 25 Population Simulator")
        root.state("zoomed")
        root.minsize(1050, 600)

        self.entries = {}
        self.history = []
        self.current_values = None
        self.batch_records = []
        self.batch_summaries = []

        self.build_ui()
        self.reset()

    def build_ui(self):
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill="both", expand=True)

        ttk.Label(
            main,
            text="UNIVERSE 25 POPULATION SIMULATOR",
            font=("Arial", 18, "bold")
        ).pack(anchor="w", pady=(0, 8))

        inputs = ttk.LabelFrame(
            main,
            text="Simulation Inputs",
            padding=8
        )
        inputs.pack(fill="x")

        fields = [
            ("males", "Initial Males", "10"),
            ("females", "Initial Females", "10"),
            ("resources", "Initial Resources", "10"),
            ("generations", "Generations (1-1000)", "100"),
            ("birth_rate", "Birth Rate (0-1)", "0.5"),
            ("death_rate", "Death Rate (0-1)", "0.5"),
            ("replenishment", "Resource Replenishment", "1"),
            ("runs", "Number of Simulations (minimum 1000)", "1000"),
            ("seed", "Random Seed", "42")
        ]

        for i, (key, label, default) in enumerate(fields):
            row, col = divmod(i, 3)

            cell = ttk.Frame(inputs)
            cell.grid(
                row=row,
                column=col,
                sticky="w",
                padx=8,
                pady=4
            )

            ttk.Label(cell, text=label).pack(anchor="w")

            entry = ttk.Entry(cell, width=18)
            entry.insert(0, default)
            entry.pack(anchor="w")

            self.entries[key] = entry

        self.unlimited_var = tk.BooleanVar(value=False)

        ttk.Checkbutton(
            inputs,
            text="Unlimited Resources",
            variable=self.unlimited_var
        ).grid(row=3, column=0, sticky="w", padx=8, pady=5)

        controls = ttk.Frame(main)
        controls.pack(fill="x", pady=8)

        ttk.Button(
            controls,
            text="Run",
            command=self.run
        ).pack(side="left", padx=3)

        ttk.Button(
            controls,
            text="Step",
            command=self.step
        ).pack(side="left", padx=3)

        ttk.Button(
            controls,
            text="Reset",
            command=self.reset
        ).pack(side="left", padx=3)

        ttk.Button(
            controls,
            text="Run 1,000+ Simulations",
            command=self.run_batch
        ).pack(side="left", padx=3)

        ttk.Button(
            controls,
            text="Save Simulation Data",
            command=self.save_data
        ).pack(side="left", padx=3)

        self.status = tk.StringVar(value="Ready")

        ttk.Label(
            controls,
            textvariable=self.status
        ).pack(side="left", padx=12)

        summary = ttk.LabelFrame(
            main,
            text="Simulation Summary",
            padding=8
        )
        summary.pack(fill="x", pady=5)

        self.summary_text = tk.StringVar(
            value="Run a simulation to view its summary."
        )

        ttk.Label(
            summary,
            textvariable=self.summary_text,
            justify="left",
            wraplength=1150
        ).pack(anchor="w")

        panels = ttk.Panedwindow(
            main,
            orient="horizontal"
        )
        panels.pack(fill="both", expand=True, pady=5)

        left = ttk.Frame(panels)
        right = ttk.Frame(panels)

        panels.add(left, weight=3)
        panels.add(right, weight=2)

        gen_box = ttk.LabelFrame(
            left,
            text="Generation Results",
            padding=5
        )
        gen_box.pack(fill="both", expand=True)

        gen_cols = (
            "generation", "males", "females",
            "births", "deaths", "resources", "total"
        )

        self.gen_table = ttk.Treeview(
            gen_box,
            columns=gen_cols,
            show="headings",
            height=12
        )

        for col, label in zip(
            gen_cols,
            ("Gen.", "Males", "Females", "Births", "Deaths", "Resources", "Total")
        ):
            self.gen_table.heading(col, text=label)
            self.gen_table.column(col, width=80, anchor="center")

        self.gen_table.pack(fill="both", expand=True)

        batch_box = ttk.LabelFrame(
            left,
            text="Multiple Simulation Results",
            padding=5
        )
        batch_box.pack(fill="both", expand=True, pady=(7, 0))

        batch_cols = (
            "run", "final", "births", "deaths", "recovery", "extinct"
        )

        self.batch_table = ttk.Treeview(
            batch_box,
            columns=batch_cols,
            show="headings",
            height=7
        )

        for col, label in zip(
            batch_cols,
            (
                "Run", "Final Population", "Births",
                "Deaths", "Recovery Gen.", "Extinct"
            )
        ):
            self.batch_table.heading(col, text=label)
            self.batch_table.column(col, width=105, anchor="center")

        self.batch_table.pack(fill="both", expand=True)

        charts = ttk.LabelFrame(
            right,
            text="Population and Resource Trends",
            padding=5
        )
        charts.pack(fill="both", expand=True)

        # Display both graphs side by side.
        charts.columnconfigure(0, weight=1)
        charts.columnconfigure(1, weight=1)
        charts.rowconfigure(0, weight=1)

        self.chart = tk.Canvas(
            charts,
            bg="white",
            height=220,
            highlightthickness=1,
            highlightbackground="#cccccc"
        )
        self.chart.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 4)
        )

        self.resource_chart = tk.Canvas(
            charts,
            bg="white",
            height=220,
            highlightthickness=1,
            highlightbackground="#cccccc"
        )
        self.resource_chart.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(4, 0)
        )

        stats = ttk.LabelFrame(
            right,
            text="Batch Summary",
            padding=8
        )
        stats.pack(fill="x", pady=(7, 0))

        self.batch_summary = tk.StringVar(
            value="No batch simulations run yet."
        )

        ttk.Label(
            stats,
            textvariable=self.batch_summary,
            justify="left",
            wraplength=400
        ).pack(anchor="w")

    def read_values(self):
        try:
            values = {
                "males": int(self.entries["males"].get()),
                "females": int(self.entries["females"].get()),
                "resources": int(self.entries["resources"].get()),
                "generations": int(self.entries["generations"].get()),
                "birth_rate": float(self.entries["birth_rate"].get()),
                "death_rate": float(self.entries["death_rate"].get()),
                "replenishment": int(self.entries["replenishment"].get()),
                "runs": int(self.entries["runs"].get()),
                "seed": int(self.entries["seed"].get()),
                "unlimited": self.unlimited_var.get()
            }

        except ValueError:
            raise ValueError(
                "Please enter valid numeric values in all input fields."
            )

        validate_inputs(values)
        return values

    def update_generation_table(self):
        for item in self.gen_table.get_children():
            self.gen_table.delete(item)

        for row in self.history:
            resources = (
                "Unlimited"
                if row["resources"] is None
                else row["resources"]
            )

            self.gen_table.insert(
                "",
                "end",
                values=(
                    row["generation"],
                    row["males"],
                    row["females"],
                    row["births"],
                    row["deaths"],
                    resources,
                    row["total"]
                )
            )

    def update_summary(self, result):
        recovery = result["recovery_generation"]

        recovery_text = (
            str(recovery)
            if recovery is not None
            else "Not reached"
        )

        resources = (
            "Unlimited"
            if result["total_resources_supplied"] is None
            else result["total_resources_supplied"]
        )

        remaining = (
            "Unlimited"
            if result["resources_remaining"] is None
            else result["resources_remaining"]
        )

        self.summary_text.set(
            f"Initial population: {result['initial_population']}    "
            f"Final population: {result['final_population']}\n"
            f"Total births: {result['total_births']}    "
            f"Total deaths: {result['total_deaths']}\n"
            f"Total resources supplied: {resources}    "
            f"Resources remaining: {remaining}\n"
            f"Population recovery generation: {recovery_text}    "
            f"Extinct: {'Yes' if result['extinct'] else 'No'}"
        )

    def draw_one_chart(self, canvas, value_key, title, line_color):
        canvas.delete("all")

        if not self.history:
            return

        width = max(canvas.winfo_width(), 350)
        height = max(canvas.winfo_height(), 180)

        left, right, top, bottom = 55, width - 15, 20, height - 35

        values = [
            row[value_key]
            for row in self.history
        ]

        if all(value is None for value in values):
            canvas.create_text(
                width / 2,
                height / 2,
                text="Resources are unlimited",
                fill="black",
                font=("Arial", 11, "bold")
            )
            canvas.create_text(
                width / 2,
                height - 12,
                text="Generation"
            )
            return

        numeric_values = [
            value for value in values
            if value is not None
        ]

        max_value = max(1, max(numeric_values))

        canvas.create_line(
            left, top, left, bottom,
            fill="black"
        )

        canvas.create_line(
            left, bottom, right, bottom,
            fill="black"
        )

        for fraction in (0, 0.5, 1):
            y = bottom - fraction * (bottom - top)

            canvas.create_line(
                left, y, right, y,
                fill="#dddddd"
            )

            canvas.create_text(
                left - 5,
                y,
                text=str(int(max_value * fraction)),
                anchor="e"
            )

        points = []

        for index, value in enumerate(values):
            if value is None:
                continue

            x = (
                left
                + index / max(1, len(values) - 1)
                * (right - left)
            )

            y = (
                bottom
                - value / max_value
                * (bottom - top)
            )

            points.extend((x, y))

        if len(points) >= 4:
            canvas.create_line(
                *points,
                fill=line_color,
                width=2
            )

        elif len(points) == 2:
            canvas.create_oval(
                points[0] - 3,
                points[1] - 3,
                points[0] + 3,
                points[1] + 3,
                fill=line_color
            )

        canvas.create_text(
            (left + right) / 2,
            height - 12,
            text="Generation"
        )

        canvas.create_text(
            12,
            (top + bottom) / 2,
            text=title,
            angle=90
        )

    def draw_chart(self):
        self.draw_one_chart(
            self.chart,
            "total",
            "Total Population",
            "#15803d"
        )

        self.draw_one_chart(
            self.resource_chart,
            "resources",
            "Remaining Resources",
            "#2563eb"
        )

    def show_single(self, history, result):
        self.history = history
        self.update_generation_table()
        self.update_summary(result)
        self.draw_chart()

    def run(self):
        try:
            values = self.read_values()

            history, result = simulate_one(
                values,
                values["seed"]
            )

            self.current_values = values
            self.show_single(history, result)

            self.status.set("Single simulation completed.")

        except (ValueError, OverflowError) as error:
            messagebox.showerror("Input Error", str(error))

    def step(self):
        try:
            values = self.read_values()

            current_generation = (
                len(self.history) - 1
                if self.current_values == values and self.history
                else 0
            )

            if current_generation >= values["generations"]:
                self.status.set(
                    "The selected generation limit has been reached."
                )
                return

            self.current_values = values

            values_for_step = {
                **values,
                "generations": current_generation + 1
            }

            history, result = simulate_one(
                values_for_step,
                values["seed"]
            )

            self.show_single(history, result)

            self.status.set(
                f"Advanced to generation {current_generation + 1}."
            )

        except (ValueError, OverflowError) as error:
            messagebox.showerror("Input Error", str(error))

    def reset(self):
        try:
            values = self.read_values()
            self.current_values = values

            self.history = [{
                "generation": 0,
                "males": values["males"],
                "females": values["females"],
                "total": values["males"] + values["females"],
                "births": 0,
                "deaths": 0,
                "resources": (
                    None
                    if values["unlimited"]
                    else values["resources"]
                )
            }]

            initial = self.history[0]

            result = {
                "initial_population": initial["total"],
                "final_population": initial["total"],
                "total_births": 0,
                "total_deaths": 0,
                "total_resources_supplied": (
                    None
                    if values["unlimited"]
                    else values["resources"]
                ),
                "resources_remaining": initial["resources"],
                "recovery_generation": (
                    0
                    if initial["total"] == 0
                    else None
                ),
                "extinct": initial["total"] == 0
            }

            self.show_single(self.history, result)
            self.status.set("Reset to Generation 0.")

        except ValueError:
            self.history = []
            self.status.set(
                "Correct the input values, then press Reset."
            )

    def run_batch(self):
        try:
            values = self.read_values()

            self.batch_records = []
            self.batch_summaries = []

            for run_number in range(values["runs"]):
                history, summary = simulate_one(
                    values,
                    values["seed"] + run_number
                )

                self.batch_records.append(
                    (run_number + 1, history)
                )

                self.batch_summaries.append(summary)

            for item in self.batch_table.get_children():
                self.batch_table.delete(item)

            for index, summary in enumerate(
                self.batch_summaries,
                start=1
            ):
                recovery = summary["recovery_generation"]

                self.batch_table.insert(
                    "",
                    "end",
                    values=(
                        index,
                        summary["final_population"],
                        summary["total_births"],
                        summary["total_deaths"],
                        (
                            recovery
                            if recovery is not None
                            else "Not reached"
                        ),
                        "Yes" if summary["extinct"] else "No"
                    )
                )

            finals = [
                item["final_population"]
                for item in self.batch_summaries
            ]

            average = sum(finals) / len(finals)

            recovered = sum(
                item["recovery_generation"] is not None
                for item in self.batch_summaries
            )

            extinct = sum(
                item["extinct"]
                for item in self.batch_summaries
            )

            self.batch_summary.set(
                f"Simulations completed: {len(finals)}\n"
                f"Average final population: {average:.2f}\n"
                f"Lowest final population: {min(finals)}\n"
                f"Highest final population: {max(finals)}\n"
                f"Population recovered: {recovered} "
                f"({recovered / len(finals) * 100:.1f}%)\n"
                f"Extinction cases: {extinct} "
                f"({extinct / len(finals) * 100:.1f}%)"
            )

            self.status.set(
                f"Completed {len(finals)} simulations."
            )

        except (ValueError, OverflowError) as error:
            messagebox.showerror("Input Error", str(error))

    def save_data(self):
        if not self.history and not self.batch_records:
            messagebox.showinfo(
                "No Data",
                "Run a simulation before saving data."
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )

        if not path:
            return

        try:
            with open(
                path,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:
                writer = csv.writer(file)

                if self.batch_records:
                    writer.writerow([
                        "Run", "Generation", "Males", "Females",
                        "Births", "Deaths", "Resources", "Total"
                    ])

                    for run_number, history in self.batch_records:
                        for row in history:
                            writer.writerow([
                                run_number,
                                row["generation"],
                                row["males"],
                                row["females"],
                                row["births"],
                                row["deaths"],
                                (
                                    "Unlimited"
                                    if row["resources"] is None
                                    else row["resources"]
                                ),
                                row["total"]
                            ])

                else:
                    writer.writerow([
                        "Generation", "Males", "Females",
                        "Births", "Deaths", "Resources", "Total"
                    ])

                    for row in self.history:
                        writer.writerow([
                            row["generation"],
                            row["males"],
                            row["females"],
                            row["births"],
                            row["deaths"],
                            (
                                "Unlimited"
                                if row["resources"] is None
                                else row["resources"]
                            ),
                            row["total"]
                        ])

            self.status.set("Simulation data saved.")

            messagebox.showinfo(
                "Saved",
                "Simulation data was saved successfully."
            )

        except OSError as error:
            messagebox.showerror("Save Error", str(error))


if __name__ == "__main__":
    root = tk.Tk()
    app = Universe25App(root)
    root.mainloop()