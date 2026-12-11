"""Run the pinned GFD oscillator on an orbit-moment QUBO with an exact oracle."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
from random import Random
from runpy import run_path

import dimod

from verify_projective_bch import echelon, matrix_rank, orbit_dictionary, reduce_binary, xor_all


OSCILLATOR_SOURCE = Path(__file__).resolve().parents[1] / "oscillator ising machine" / "oscillator_ising.py"


def independent_coordinates(columns):
    chosen = []
    rows = []
    for coordinate in range(15):
        row = sum(((column >> coordinate) & 1) << j for j, column in enumerate(columns))
        if reduce_binary(row, echelon(rows)):
            rows.append(row)
            chosen.append(coordinate)
    assert len(chosen) == 9
    return chosen


def model_for_target(target, columns, coordinates):
    model = dimod.BinaryQuadraticModel({j: 1 for j in range(len(columns))}, {}, 0, dimod.BINARY)
    penalty = 4
    for coordinate in coordinates:
        rhs = (target >> coordinate) & 1
        containing = [j for j, column in enumerate(columns) if (column >> coordinate) & 1]
        slack_bits = (len(containing)//2).bit_length()
        terms = [(j, 1) for j in containing]
        terms += [(f"slack_{coordinate}_{k}", -(2 << k)) for k in range(slack_bits)]
        model.add_linear_equality_constraint(terms, lagrange_multiplier=penalty, constant=-rhs)
    return model


def oracle_energy(target, choice, columns, coordinates, model):
    sample = {label: 0 for label in model.variables}
    for index in choice:
        sample[index] = 1
    for coordinate in coordinates:
        count = sum((columns[index] >> coordinate) & 1 for index in choice)
        delta = count - ((target >> coordinate) & 1)
        assert delta >= 0 and delta % 2 == 0
        slack = delta//2
        for bit in range(slack.bit_length()):
            sample[f"slack_{coordinate}_{bit}"] = (slack >> bit) & 1
    return model.energy(sample)


def run(per_rank, num_reads, steps, seed):
    _, columns, choices, _ = orbit_dictionary()
    coordinates = independent_coordinates(columns)
    generator = Random(seed)
    sampler_type = run_path(str(OSCILLATOR_SOURCE))["OscillatorIsingSampler"]
    sampler = sampler_type()
    grouped = defaultdict(list)
    for target in sorted(choices):
        rank = matrix_rank(target)
        grouped[rank].append(target)
        model = model_for_target(target, columns, coordinates)
        assert oracle_energy(target, choices[target], columns, coordinates, model) == len(choices[target])
    totals = {}
    for rank in (2, 4, 6):
        chosen = sorted(generator.sample(grouped[rank], per_rank))
        target_results = []
        for target in chosen:
            model = model_for_target(target, columns, coordinates)
            samples = sampler.sample(model, num_reads=num_reads, steps=steps, seed=seed + target)
            best = float(samples.first.energy)
            projected_weights = []
            for sample in samples.samples():
                selected = [j for j in range(len(columns)) if sample[j]]
                if xor_all(columns[j] for j in selected) == target:
                    projected_weights.append(len(selected))
            optimum = len(choices[target])
            assert best + 1e-10 >= optimum
            target_results.append({
                "target": target,
                "exact_minimum_selected_lines": optimum,
                "best_raw_qubo_energy": best,
                "number_of_feasible_projected_reads": len(projected_weights),
                "best_projected_weight": min(projected_weights, default=None),
            })
        totals[rank] = {
            "instances": len(chosen),
            "raw_qubo_ground_state_hits": sum(t["best_raw_qubo_energy"] == t["exact_minimum_selected_lines"]
                                               for t in target_results),
            "instances_with_any_feasible_projected_read": sum(t["number_of_feasible_projected_reads"] > 0
                                                                for t in target_results),
            "instances_with_any_optimal_projected_read": sum(t["best_projected_weight"] ==
                                                              t["exact_minimum_selected_lines"]
                                                              for t in target_results),
            "details": target_results,
        }
    model = model_for_target(0, columns, coordinates)
    return {
        "qubo_oracle_certified_targets": len(choices),
        "decision_variables": len(columns),
        "independent_parity_constraints": len(coordinates),
        "variables_including_binary_slack": model.num_variables,
        "couplers": model.num_interactions,
        "reads_per_case": num_reads,
        "steps": steps,
        "selection_seed": seed,
        "results_by_moment_rank": totals,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-rank", type=int, default=10)
    parser.add_argument("--reads", type=int, default=20)
    parser.add_argument("--steps", type=int, default=8000)
    parser.add_argument("--seed", type=int, default=20261211)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    print(json.dumps(run(args.per_rank, args.reads, args.steps, args.seed), indent=2))
