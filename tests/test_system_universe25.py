import unittest

import universe25_gui as sim

BASE = dict(males=10, females=10, resources=10, generations=5,
            birth_rate=0.5, death_rate=0.0, replenishment=0,
            runs=1000, seed=42, unlimited=False)


def validate(values, batch=False):
    try:
        sim.validate_inputs(values, check_runs=batch)
    except TypeError:
        sim.validate_inputs(values)


def run(**changes):
    values = {**BASE, **changes}
    validate(values)
    return sim.simulate_one(values, values["seed"])


def row(record):
    return (record["males"], record["females"], record["births"],
            record["deaths"], record["resources"])


class AcceptanceTests(unittest.TestCase):

    def test_A1_no_reproduction_no_females(self):
        history, _ = run(males=5, females=0, resources=50, generations=30,
                         birth_rate=1.0, death_rate=0.1, replenishment=2)
        self.assertTrue(all(r["births"] == 0 for r in history))

    def test_A2_no_population_stays_zero(self):
        history, summary = run(males=0, females=0, generations=30,
                               birth_rate=1.0, death_rate=0.5, replenishment=3)
        for r in history:
            self.assertEqual((r["males"], r["females"], r["total"], r["births"]),
                             (0, 0, 0, 0))
        self.assertTrue(summary["extinct"])

    def test_A3_resource_starvation(self):
        history, _ = run(males=5, females=5, resources=12, generations=2,
                         birth_rate=1.0)
        self.assertEqual(row(history[1]), (6, 6, 2, 0, 0))
        self.assertEqual(row(history[2]), (0, 0, 0, 12, 0))
        self.assertTrue(all(r["resources"] >= 0 for r in history))

    def test_A4_conservation_with_random_deaths(self):
        # male + female = total, and next total = total + births - deaths,
        # checked in limited and unlimited mode with random deaths
        scenarios = [
            dict(),
            dict(death_rate=0.5, replenishment=1, generations=40),
            dict(males=30, females=30, resources=200, death_rate=0.2,
                 birth_rate=0.9, replenishment=10, generations=60),
            dict(death_rate=0.3, birth_rate=0.6, unlimited=True, generations=40),
            dict(resources=0, death_rate=0.4, replenishment=2, generations=20),
            dict(males=1, females=1, death_rate=0.1, birth_rate=1.0,
                 unlimited=True, generations=30, seed=7),
        ]
        for changes in scenarios:
            history, _ = run(**changes)
            for r in history:
                self.assertEqual(r["total"], r["males"] + r["females"])
                self.assertGreaterEqual(min(r["males"], r["females"],
                                            r["births"], r["deaths"]), 0)
                if r["resources"] is not None:
                    self.assertGreaterEqual(r["resources"], 0)
            for prev, cur in zip(history, history[1:]):
                self.assertEqual(cur["total"],
                                 prev["total"] + cur["births"] - cur["deaths"])

    def test_A5_reproducibility_with_seed(self):
        a, _ = run(death_rate=0.3, generations=40, resources=100, replenishment=5, seed=7)
        b, _ = run(death_rate=0.3, generations=40, resources=100, replenishment=5, seed=7)
        c, _ = run(death_rate=0.3, generations=40, resources=100, replenishment=5, seed=8)
        self.assertEqual(a, b)       # same seed, same report
        self.assertNotEqual(a, c)    # different seed, different run


class NormalTests(unittest.TestCase):

    def test_N1_resource_shortage_and_leftover_slot(self):
        history, _ = run(males=6, females=4, resources=5, generations=1)
        self.assertEqual(row(history[1]), (3, 2, 0, 5, 0))

        history, _ = run(males=5, females=4, resources=4, generations=1,
                         birth_rate=0.0)
        self.assertEqual(row(history[1]), (2, 2, 0, 5, 0))

    def test_N2_unlimited_resources(self):
        history, summary = run(generations=3, birth_rate=1.0, unlimited=True)
        self.assertEqual([r["total"] for r in history], [20, 30, 45, 68])
        self.assertTrue(all(r["resources"] is None for r in history))
        self.assertIsNone(summary["resources_remaining"])

    def test_N3_random_deaths_follow_death_rate(self):
        # Mean deaths out of 100 mice at rate 0.3 should be about 30
        import random
        rng = random.Random(5)
        draws = [sim.calculate_deaths(100, 0.3, rng) for _ in range(5000)]
        self.assertAlmostEqual(sum(draws) / len(draws), 30, delta=1)


class BoundaryTests(unittest.TestCase):

    def test_B1_death_rate_one_kills_everyone(self):
        history, summary = run(resources=100, generations=1, death_rate=1.0)
        self.assertEqual(row(history[1]), (0, 0, 0, 20, 100))
        self.assertTrue(summary["extinct"])

    def test_B2_maximum_1000_generations(self):
        history, _ = run(generations=1000, resources=500, replenishment=20,
                         birth_rate=0.5, death_rate=0.2)
        self.assertEqual(len(history), 1001)
        self.assertEqual(history[-1]["generation"], 1000)


class InvalidInputTests(unittest.TestCase):

    def test_I1_negative_males(self):
        with self.assertRaises(ValueError):
            run(males=-1)

    def test_I2_birth_rate_above_one(self):
        with self.assertRaisesRegex(ValueError, "between 0 and 1"):
            run(birth_rate=1.5)

    def test_I3_generations_above_1000(self):
        with self.assertRaisesRegex(ValueError, "between 1 and 1,000"):
            run(generations=1001)

    def test_I4_fewer_than_1000_simulations(self):
        # the batch button needs at least 1,000 simulations
        with self.assertRaisesRegex(ValueError, "at least 1,000"):
            validate({**BASE, "runs": 999}, batch=True)


class StepTest(unittest.TestCase):

    def test_S1_step_matches_run(self):
        # The Step button re-runs the same seed for one more generation, so
        # each step must equal the first rows of the full run.
        full, _ = run(generations=50, death_rate=0.3, resources=100,
                      replenishment=5, seed=3)
        for k in (1, 5, 20, 50):
            partial, _ = run(generations=k, death_rate=0.3, resources=100,
                             replenishment=5, seed=3)
            self.assertEqual(partial, full[:k + 1])


if __name__ == "__main__":
    unittest.main(verbosity=2)