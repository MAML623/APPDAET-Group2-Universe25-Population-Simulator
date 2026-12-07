import math
import random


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
