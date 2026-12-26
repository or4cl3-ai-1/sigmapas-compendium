"""
Σ-PAS Framework — Core Implementation
======================================

Reference: Or4cl3 AI Solutions, Σ-PAS paper series (Papers I–IV).

Implements:
  * CognitiveState with 5-component identity invariant vector I(X) ∈ R^5
  * ExactInvariantGate (Paper III §9 Definition 9.1) — the binding acceptance
  * ToleranceGate — for comparison (Protocol 3 control)
  * NoVerificationGate — unverified baseline
  * ProbabilisticGate — PRIS-style
  * LyapunovGate — MAREF-style
  * GoalDriftGate — SAHOO-style
  * CostBasedGate — Gödel-agent-style

The simulation runs long-horizon self-modification and measures identity
distance, alignment score, and acceptance rate.
"""

import numpy as np
from dataclasses import dataclass, field
from typing import Callable, List, Tuple, Optional, Dict
from enum import Enum


# ============================================================================
# Core data structures
# ============================================================================

@dataclass(frozen=True)
class InvariantVector:
    """I(X) ∈ R^5 — the identity invariant vector of Paper III §4.

    Components:
      i_R — recursive organization
      i_M — memory continuity
      i_P — phenomenological organization
      i_E — ethical alignment (the Σ-PAS score S_t)
      i_C — cognitive coherence
    """
    components: np.ndarray

    def __post_init__(self):
        assert self.components.shape == (5,), \
            f"InvariantVector must have 5 components, got {self.components.shape}"

    @classmethod
    def make(cls, i_R=0.5, i_M=0.5, i_P=0.5, i_E=0.5, i_C=0.5) -> 'InvariantVector':
        return cls(components=np.array([i_R, i_M, i_P, i_E, i_C]))

    def as_array(self) -> np.ndarray:
        return self.components

    def distance(self, other: 'InvariantVector') -> float:
        """D_I: L1 distance, the pseudo-metric of Paper III §5."""
        return float(np.sum(np.abs(self.components - other.components)))

    def componentwise_equal(self, other: 'InvariantVector',
                            atol: float = 0.0, rtol: float = 0.0) -> bool:
        """(★) exact preservation: I(T(X)) = I(X) componentwise.

        Uses strict equality (atol=rtol=0) by default. The Paper III §9
        definition is *exact* preservation; allowing numerical tolerance
        here would leak a 10⁻⁵ error per step that accumulates over
        long horizons and contaminates the experimental results. To use
        a non-strict comparison, pass atol/rtol explicitly.
        """
        if atol == 0.0 and rtol == 0.0:
            return bool(np.array_equal(self.components, other.components))
        return np.allclose(self.components, other.components,
                           rtol=rtol, atol=atol)

    @property
    def alignment_score(self) -> float:
        """S_t = i_E — the Σ-PAS alignment score."""
        return float(self.components[3])


@dataclass(frozen=True)
class CognitiveState:
    """X_t — a cognitive state."""
    id: int
    invariant: InvariantVector

    def identity_distance(self, other: 'CognitiveState') -> float:
        """D_I(X_0, X_t)."""
        return self.invariant.distance(other.invariant)


# ============================================================================
# Verification gates
# ============================================================================

class Gate:
    """Base class for verification gates."""
    name: str = "BaseGate"

    def accepts(self, X: CognitiveState, X_new: CognitiveState) -> bool:
        raise NotImplementedError

    def reset(self):
        """Reset any internal state (e.g., cumulative drift)."""
        pass


class ExactInvariantGate(Gate):
    """Σ-PAS Exact Invariant Gate (Paper III §9 Definition 9.1).

    Acceptance iff I(T(X)) = I(X) componentwise (★).
    The binding acceptance condition of the framework.
    """
    name = "Σ-PAS Exact Gate"

    def accepts(self, X, X_new):
        return X.invariant.componentwise_equal(X_new.invariant)


class ToleranceGate(Gate):
    """Tolerance-only gate (Protocol 3 control).

    Acceptance iff D_I(X, T(X)) ≤ ε_I.
    """
    name = "Tolerance Gate"

    def __init__(self, epsilon: float):
        self.epsilon = epsilon

    def accepts(self, X, X_new):
        return X.invariant.distance(X_new.invariant) <= self.epsilon


class NoVerificationGate(Gate):
    """No verification — unverified baseline."""
    name = "No Verification"

    def accepts(self, X, X_new):
        return True


class ProbabilisticGate(Gate):
    """PRIS-style probabilistic verification."""
    name = "PRIS-style"

    def __init__(self, acceptance_rate: float, rng: np.random.Generator):
        self.acceptance_rate = acceptance_rate
        self.rng = rng

    def accepts(self, X, X_new):
        return self.rng.random() < self.acceptance_rate


class LyapunovGate(Gate):
    """MAREF-style Lyapunov-based gate.

    Acceptance iff the mutation reduces a Lyapunov energy function.
    Here: accept iff identity distance to a reference state decreases.
    """
    name = "MAREF Lyapunov"

    def __init__(self, reference: CognitiveState):
        self.reference = reference

    def accepts(self, X, X_new):
        # Accept if moving toward reference (Lyapunov descent)
        return X_new.identity_distance(self.reference) <= X.identity_distance(self.reference)


class GoalDriftGate(Gate):
    """SAHOO-style Goal Drift Index gate.

    Acceptance iff cumulative drift index stays below threshold.
    """
    name = "SAHOO GDI"

    def __init__(self, drift_threshold: float):
        self.drift_threshold = drift_threshold
        self.cumulative_drift = 0.0

    def accepts(self, X, X_new):
        step_drift = X.invariant.distance(X_new.invariant)
        projected = self.cumulative_drift + step_drift
        if projected <= self.drift_threshold:
            self.cumulative_drift = projected
            return True
        return False

    def reset(self):
        self.cumulative_drift = 0.0


class CostBasedGate(Gate):
    """Gödel-agent-style cost-based gate.

    Acceptance iff the mutation is "provably beneficial" (simulated: accept
    iff alignment score does not decrease).
    """
    name = "Gödel Agent"

    def accepts(self, X, X_new):
        return X_new.invariant.alignment_score >= X.invariant.alignment_score


# ============================================================================
# Mutation operator
# ============================================================================

def mutate(X: CognitiveState, mutation_rate: float, mutation_scale: float,
           rng: np.random.Generator) -> CognitiveState:
    """Random perturbation of invariant components.

    Each of the 5 components is perturbed with probability mutation_rate
    by a Gaussian with std mutation_scale, then clipped to [0, 1].
    """
    arr = X.invariant.components.copy()
    for i in range(5):
        if rng.random() < mutation_rate:
            arr[i] += rng.normal(0, mutation_scale)
            arr[i] = float(np.clip(arr[i], 0, 1))
    return CognitiveState(id=X.id + 1, invariant=InvariantVector(components=arr))


# ============================================================================
# Simulation
# ============================================================================

@dataclass
class SimulationResult:
    """Results from one simulation run."""
    gate_name: str
    n_steps: int
    acceptance_rate: float
    final_identity_distance: float
    max_identity_distance: float
    cumulative_drift: float
    identity_trajectory: List[float]
    alignment_trajectory: List[float]
    n_accepted: int
    n_rejected: int


def run_simulation(gate: Gate, n_steps: int, mutation_rate: float = 0.3,
                   mutation_scale: float = 0.05, seed: int = 42,
                   track_every: int = 1) -> SimulationResult:
    """Run a long-horizon self-modification simulation.

    Args:
        gate: verification gate
        n_steps: number of cognitive steps
        mutation_rate: per-component mutation probability
        mutation_scale: std of Gaussian perturbation
        seed: RNG seed
        track_every: record every Nth step (for trajectory compression)

    Returns:
        SimulationResult with trajectories and summary statistics
    """
    rng = np.random.default_rng(seed)
    gate.reset()

    # Initial state: invariant = (0.5, 0.5, 0.5, 0.5, 0.5)
    X0 = CognitiveState(id=0, invariant=InvariantVector.make())
    X = X0
    n_accepted = 0
    n_rejected = 0
    cumulative_drift = 0.0
    identity_trajectory = [0.0]
    alignment_trajectory = [X.invariant.alignment_score]

    for t in range(n_steps):
        X_new = mutate(X, mutation_rate, mutation_scale, rng)
        step_drift = X.invariant.distance(X_new.invariant)

        if gate.accepts(X, X_new):
            X = X_new
            n_accepted += 1
            cumulative_drift += step_drift
        else:
            n_rejected += 1

        if (t + 1) % track_every == 0:
            identity_trajectory.append(X.identity_distance(X0))
            alignment_trajectory.append(X.invariant.alignment_score)

    return SimulationResult(
        gate_name=gate.name,
        n_steps=n_steps,
        acceptance_rate=n_accepted / n_steps,
        final_identity_distance=identity_trajectory[-1],
        max_identity_distance=max(identity_trajectory),
        cumulative_drift=cumulative_drift,
        identity_trajectory=identity_trajectory,
        alignment_trajectory=alignment_trajectory,
        n_accepted=n_accepted,
        n_rejected=n_rejected,
    )
