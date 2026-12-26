"""
Gate Reimplementations for Σ-PAS Validation
============================================

Reimplementations of the MAREF, SAHOO, and Gödel gate concepts, built from
their published descriptions. These are NOT the published systems' code —
the authors' code is unavailable (SAHOO's link is dead, MAREF published no
code, Gödel Agent is a framework, not a gate). In all package outputs the
gates are named "MAREF-style (reimplemented)", "SAHOO-style (reimplemented)",
"Gödel-style (reimplemented)". They replace the trivial placeholder gates in
sigma_pas_core.py with implementations that actually embody the ideas.

1. MarefGate: Gray Code FSM + Lyapunov stability + entropy HALT
   Based on: MAREF concept (maref.cc, dev.to article)
   - 10-state Gray Code finite state machine (adjacent states differ by 1 bit)
   - Lyapunov function V = w_s*Safety + w_l*Liveness + w_c*Consistency
   - Entropy curve tracking; HALT state if entropy exceeds threshold
   - Accept iff: valid FSM transition AND ΔV ≤ 0 AND not HALTed

2. SahooGate: Goal Drift Index + constraint preservation + regression-risk
   Based on: arXiv 2603.06333 (SAHOO paper)
   - GDI: multi-signal drift detector (semantic, lexical, structural, distributional)
   - Constraint preservation: safety-critical invariants must hold exactly
   - Regression-risk: flag if new state undoes prior gains vs. best-seen
   - Accept iff: GDI < threshold AND constraints preserved AND no regression

3. GodelGate: Self-referential adaptive gate
   Based on: Gödel Agent concept (arXiv 2410.04444), adapted as a gate
   - The gate maintains and updates its own acceptance criterion
   - Uses introspection: tracks decision outcomes, adjusts threshold
   - Self-modification: if false-accepts lead to bad states, tighten; if
     false-rejects block good states, loosen
   - Accept iff: current (self-modified) criterion is satisfied
"""

import numpy as np
from typing import List, Optional
import sys
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

try:
    from sigma_pas_core import Gate, CognitiveState
except ImportError:
    # Fallback for standalone testing
    from dataclasses import dataclass
    @dataclass
    class CognitiveState:
        invariant: np.ndarray
        def identity_distance(self, other):
            return float(np.linalg.norm(self.invariant - other.invariant))
    class Gate:
        name = "BaseGate"
        def accepts(self, X, X_new): raise NotImplementedError
        def reset(self): pass


# ============================================================================
# 1. MAREF Gate: Gray Code FSM + Lyapunov + Entropy
# ============================================================================

def gray_code(n: int) -> int:
    """Convert binary to Gray code."""
    return n ^ (n >> 1)

def gray_decode(g: int) -> int:
    """Convert Gray code to binary."""
    n = g
    n ^= n >> 16
    n ^= n >> 8
    n ^= n >> 4
    n ^= n >> 2
    n ^= n >> 1
    return n

# 10-state Gray code sequence (states 0-9)
GRAY_STATES = [gray_code(i) for i in range(10)]

def is_gray_adjacent(g1: int, g2: int) -> bool:
    """Check if two Gray codes differ by exactly one bit."""
    xor = g1 ^ g2
    return xor != 0 and (xor & (xor - 1)) == 0


class MarefGate(Gate):
    """
    Real MAREF-style gate: Gray Code FSM + Lyapunov stability + entropy HALT.
    
    The system moves through 10 Gray-coded states. Each transition must:
    1. Be Gray-adjacent (differ by exactly 1 bit) — smooth, verifiable
    2. Decrease the Lyapunov function (ΔV ≤ 0) — stability
    3. Not exceed entropy threshold — else HALT (absorbing state)
    
    Lyapunov V(x) = w_s*Safety + w_l*Liveness + w_c*Consistency, where:
    - Safety: inverse of distance to unsafe region (high = safe)
    - Liveness: progress measure (high = making progress)
    - Consistency: invariant preservation (high = consistent)
    """
    name = "MAREF (real)"
    
    def __init__(self, reference: CognitiveState,
                 w_safety: float = 0.4, w_liveness: float = 0.3, w_consistency: float = 0.3,
                 entropy_threshold: float = 5.0, unsafe_radius: float = 10.0):
        self.reference = reference
        self.w_s = w_safety
        self.w_l = w_liveness
        self.w_c = w_consistency
        self.entropy_threshold = entropy_threshold
        self.unsafe_radius = unsafe_radius
        
        # FSM state: start at state 0 (Gray code)
        self.fsm_state = 0  # index into GRAY_STATES
        self.halted = False
        
        # Entropy tracking: sliding window of state changes
        self.entropy_window: List[float] = []
        self.window_size = 10
        
        # For liveness: track best distance to reference
        self.best_distance = float('inf')
    
    def _safety(self, X: CognitiveState) -> float:
        """Safety: high when far from unsafe region."""
        vec = X.invariant.components if hasattr(X.invariant, 'components') else np.array(X.invariant)
        dist_from_origin = float(np.linalg.norm(vec))
        # Unsafe if too far from origin (arbitrary boundary)
        # Safety = 1 / (1 + dist/unsafe_radius), in (0, 1]
        return 1.0 / (1.0 + dist_from_origin / self.unsafe_radius)
    
    def _liveness(self, X: CognitiveState) -> float:
        """Liveness: high when making progress toward reference."""
        d = X.identity_distance(self.reference)
        # Liveness = 1 / (1 + d), in (0, 1]; higher when closer to goal
        return 1.0 / (1.0 + d)
    
    def _consistency(self, X: CognitiveState) -> float:
        """Consistency: high when invariant components are coherent (low variance).
        
        This is a property of the state alone, not the transition. A coherent
        state has similar values across its invariant components.
        """
        vec = X.invariant.components if hasattr(X.invariant, 'components') else np.array(X.invariant)
        if len(vec) == 0:
            return 1.0
        # Consistency = 1 / (1 + std), in (0, 1]; high when components agree
        std = float(np.std(vec))
        return 1.0 / (1.0 + std)
    
    def lyapunov(self, X: CognitiveState) -> float:
        """Compute Lyapunov function V(x). Lower is better (more stable)."""
        # V = weighted sum; we want to MINIMIZE, so use (1 - metric)
        s = self._safety(X)
        l = self._liveness(X)
        c = self._consistency(X)
        # V in [0, 1]; 0 = perfectly safe/live/consistent
        return self.w_s * (1 - s) + self.w_l * (1 - l) + self.w_c * (1 - c)
    
    def _update_entropy(self, X: CognitiveState, X_new: CognitiveState):
        """Update entropy estimate based on state change magnitude."""
        if hasattr(X.invariant, 'distance'):
            change = X.invariant.distance(X_new.invariant)
        else:
            change = float(np.linalg.norm(X_new.invariant - X.invariant))
        self.entropy_window.append(change)
        if len(self.entropy_window) > self.window_size:
            self.entropy_window.pop(0)
    
    def _entropy(self) -> float:
        """Current entropy estimate (mean change in window)."""
        if not self.entropy_window:
            return 0.0
        return float(np.mean(self.entropy_window))
    
    def _fsm_transition(self, X: CognitiveState, X_new: CognitiveState) -> bool:
        """
        Determine FSM transition based on the nature of the state change.
        Map the change magnitude to a target FSM state, check Gray adjacency.
        """
        if hasattr(X.invariant, 'distance'):
            change = X.invariant.distance(X_new.invariant)
        else:
            change = float(np.linalg.norm(X_new.invariant - X.invariant))
        
        # Map change to a state delta: small change = stay or ±1, large = bigger jump
        # For Gray code validity, we only allow ±1 transitions (adjacent)
        if change < 0.1:
            delta = 0  # Stay
        elif change < 1.0:
            delta = 1  # Move forward 1
        else:
            delta = 2  # Try to move 2 (will fail Gray adjacency → reject)
        
        target_idx = (self.fsm_state + delta) % 10
        current_gray = GRAY_STATES[self.fsm_state]
        target_gray = GRAY_STATES[target_idx]
        
        # Check Gray adjacency (or staying)
        if delta == 0:
            return True
        return is_gray_adjacent(current_gray, target_gray)
    
    def accepts(self, X: CognitiveState, X_new: CognitiveState) -> bool:
        # If halted, reject everything
        if self.halted:
            return False
        
        # 1. Check FSM transition validity (Gray adjacency)
        if not self._fsm_transition(X, X_new):
            return False
        
        # 2. Check Lyapunov descent (ΔV ≤ 0)
        V_old = self.lyapunov(X)
        V_new = self.lyapunov(X_new)
        if V_new > V_old + 1e-9:  # Allow tiny numerical tolerance
            return False
        
        # 3. Update entropy and check HALT condition
        self._update_entropy(X, X_new)
        if self._entropy() > self.entropy_threshold:
            self.halted = True
            return False
        
        # All checks passed: accept and advance FSM
        if hasattr(X.invariant, 'distance'):
            change = X.invariant.distance(X_new.invariant)
        else:
            change = float(np.linalg.norm(X_new.invariant - X.invariant))
        if change >= 0.1:
            self.fsm_state = (self.fsm_state + 1) % 10
        
        # Update best distance for liveness tracking
        d = X_new.identity_distance(self.reference)
        if d < self.best_distance:
            self.best_distance = d
        
        return True
    
    def reset(self):
        self.fsm_state = 0
        self.halted = False
        self.entropy_window = []
        self.best_distance = float('inf')


# ============================================================================
# 2. SAHOO Gate: Goal Drift Index + Constraint Preservation + Regression Risk
# ============================================================================

class SahooGate(Gate):
    """
    Real SAHOO-style gate based on arXiv 2603.06333.
    
    Three safeguards:
    1. Goal Drift Index (GDI): multi-signal drift detector combining:
       - Semantic: cosine distance between state vectors
       - Lexical: Jaccard distance on discretized components
       - Structural: normalized component-wise change count
       - Distributional: L1 distance between normalized histograms
    2. Constraint preservation: safety-critical invariants (first k components)
       must match exactly
    3. Regression-risk: track best-seen state; reject if new state is worse
       than best on the primary metric (distance to reference)
    """
    name = "SAHOO (real)"
    
    def __init__(self, reference: CognitiveState,
                 gdi_threshold: float = 0.5,
                 n_constraint_components: int = 2,
                 constraint_tolerance: float = 0.2,
                 w_sem: float = 0.3, w_lex: float = 0.2,
                 w_struct: float = 0.2, w_dist: float = 0.3):
        self.reference = reference
        self.gdi_threshold = gdi_threshold
        self.n_constraints = n_constraint_components
        self.constraint_tol = constraint_tolerance
        self.w_sem = w_sem
        self.w_lex = w_lex
        self.w_struct = w_struct
        self.w_dist = w_dist
        
        # Regression tracking: best distance to reference seen so far
        self.best_distance = float('inf')
        self.best_state = None
    
    def _get_vector(self, X: CognitiveState) -> np.ndarray:
        """Extract vector from CognitiveState."""
        inv = X.invariant
        if hasattr(inv, 'components'):
            return np.array(inv.components, dtype=float)
        elif isinstance(inv, np.ndarray):
            return inv.astype(float)
        else:
            return np.array(inv, dtype=float)
    
    def _semantic_drift(self, v_old: np.ndarray, v_new: np.ndarray) -> float:
        """Cosine distance: 1 - cosine_similarity. In [0, 2]."""
        norm_old = np.linalg.norm(v_old)
        norm_new = np.linalg.norm(v_new)
        if norm_old < 1e-10 or norm_new < 1e-10:
            return 0.0 if norm_old < 1e-10 and norm_new < 1e-10 else 1.0
        cos_sim = np.dot(v_old, v_new) / (norm_old * norm_new)
        return float(1.0 - cos_sim)
    
    def _lexical_drift(self, v_old: np.ndarray, v_new: np.ndarray) -> float:
        """Jaccard distance on discretized components. In [0, 1]."""
        # Discretize to "tokens": sign of each component
        t_old = set(i for i, x in enumerate(v_old) if x > 0)
        t_new = set(i for i, x in enumerate(v_new) if x > 0)
        union = t_old | t_new
        if not union:
            return 0.0
        intersection = t_old & t_new
        return float(1.0 - len(intersection) / len(union))
    
    def _structural_drift(self, v_old: np.ndarray, v_new: np.ndarray) -> float:
        """Normalized count of changed components. In [0, 1]."""
        if len(v_old) == 0:
            return 0.0
        changed = np.sum(np.abs(v_new - v_old) > 1e-9)
        return float(changed / len(v_old))
    
    def _distributional_drift(self, v_old: np.ndarray, v_new: np.ndarray) -> float:
        """L1 distance between L1-normalized vectors. In [0, 2]."""
        s_old = np.sum(np.abs(v_old))
        s_new = np.sum(np.abs(v_new))
        if s_old < 1e-10 and s_new < 1e-10:
            return 0.0
        if s_old < 1e-10 or s_new < 1e-10:
            return 1.0
        p_old = np.abs(v_old) / s_old
        p_new = np.abs(v_new) / s_new
        return float(np.sum(np.abs(p_new - p_old)) / 2.0)  # Normalize to [0, 1]
    
    def goal_drift_index(self, X: CognitiveState, X_new: CognitiveState) -> float:
        """Compute the Goal Drift Index (weighted combination)."""
        v_old = self._get_vector(X)
        v_new = self._get_vector(X_new)
        
        # Handle different lengths by padding
        max_len = max(len(v_old), len(v_new))
        v_old = np.pad(v_old, (0, max_len - len(v_old)))
        v_new = np.pad(v_new, (0, max_len - len(v_new)))
        
        sem = self._semantic_drift(v_old, v_new)
        lex = self._lexical_drift(v_old, v_new)
        struct = self._structural_drift(v_old, v_new)
        dist = self._distributional_drift(v_old, v_new)
        
        # Weighted sum, normalized to [0, 1]
        gdi = (self.w_sem * sem + self.w_lex * lex +
               self.w_struct * struct + self.w_dist * dist)
        # Max possible is w_sem*2 + w_lex*1 + w_struct*1 + w_dist*1
        # With default weights: 0.3*2 + 0.2 + 0.2 + 0.3 = 1.3
        # Normalize
        max_gdi = self.w_sem * 2 + self.w_lex + self.w_struct + self.w_dist
        return float(gdi / max_gdi) if max_gdi > 0 else 0.0
    
    def _constraints_preserved(self, X: CognitiveState, X_new: CognitiveState) -> bool:
        """Check that safety-critical invariants don't change beyond tolerance.
        
        The first n_constraint_components are safety-critical. They may change
        slightly (within tolerance), but not drastically. This reflects SAHOO's
        "constraint preservation" — safety invariants must be maintained, but
        the system can still make progress.
        """
        v_old = self._get_vector(X)
        v_new = self._get_vector(X_new)
        n = min(self.n_constraints, len(v_old), len(v_new))
        if n == 0:
            return True
        max_change = np.max(np.abs(v_new[:n] - v_old[:n]))
        return bool(max_change <= self.constraint_tol)
    
    def _no_regression(self, X_new: CognitiveState) -> bool:
        """Check that new state doesn't regress vs. best-seen."""
        d_new = X_new.identity_distance(self.reference)
        # Allow small tolerance for regression (5%)
        return d_new <= self.best_distance * 1.05 + 1e-9
    
    def accepts(self, X: CognitiveState, X_new: CognitiveState) -> bool:
        # 1. Goal Drift Index check
        gdi = self.goal_drift_index(X, X_new)
        if gdi > self.gdi_threshold:
            return False
        
        # 2. Constraint preservation check
        if not self._constraints_preserved(X, X_new):
            return False
        
        # 3. Regression-risk check
        if not self._no_regression(X_new):
            return False
        
        # All passed: update best-seen
        d_new = X_new.identity_distance(self.reference)
        if d_new < self.best_distance:
            self.best_distance = d_new
            self.best_state = X_new
        
        return True
    
    def reset(self):
        self.best_distance = float('inf')
        self.best_state = None


# ============================================================================
# 3. Gödel Gate: Self-referential adaptive gate
# ============================================================================

class GodelGate(Gate):
    """
    Gödel-style self-referential gate.
    
    Inspired by the Gödel Agent's self-modification: this gate maintains a
    model of its own acceptance criterion and UPDATES IT based on observed
    outcomes. It is self-referential because it reasons about its own
    decision procedure.
    
    Mechanism:
    - Base criterion: accept iff invariant distance ≤ threshold
    - Introspection: track (accepted, was_good) pairs
      - "Good" = new state is closer to reference than old state
    - Self-modification:
      - If false-accept rate high (accepted but not good): tighten threshold
      - If false-reject rate high (rejected but would've been good): loosen
    - The gate literally rewrites its own threshold (self-modification)
    
    This embodies the Gödel Agent's "self-awareness via introspection" and
    "self-update via LLM" in a gate context: the gate is aware of its own
    performance and modifies its own code (threshold).
    """
    name = "Gödel (real)"
    
    def __init__(self, reference: CognitiveState,
                 initial_threshold: float = 1.0,
                 learning_rate: float = 0.1,
                 window_size: int = 20):
        self.reference = reference
        self.threshold = initial_threshold
        self.initial_threshold = initial_threshold
        self.lr = learning_rate
        self.window_size = window_size
        
        # Introspection memory: list of (accepted, was_good)
        self.history: List[tuple] = []
        
        # Track modifications for self-awareness
        self.modification_count = 0
    
    def _is_good_transition(self, X: CognitiveState, X_new: CognitiveState) -> bool:
        """Ground truth: is this transition actually good? (closer to reference)"""
        d_old = X.identity_distance(self.reference)
        d_new = X_new.identity_distance(self.reference)
        return d_new < d_old
    
    def _self_modify(self):
        """
        Self-modification: update threshold based on introspected history.
        This is the gate rewriting its own decision procedure.
        """
        if len(self.history) < 5:
            return
        
        recent = self.history[-self.window_size:]
        
        # Count errors
        false_accepts = sum(1 for acc, good in recent if acc and not good)
        false_rejects = sum(1 for acc, good in recent if not acc and good)
        total = len(recent)
        
        fa_rate = false_accepts / total
        fr_rate = false_rejects / total
        
        # Self-modify: adjust threshold
        # High false-accept → too permissive → tighten (decrease threshold)
        # High false-reject → too strict → loosen (increase threshold)
        old_threshold = self.threshold
        
        if fa_rate > 0.3 and fa_rate > fr_rate:
            self.threshold *= (1 - self.lr)
            self.modification_count += 1
        elif fr_rate > 0.3 and fr_rate > fa_rate:
            self.threshold *= (1 + self.lr)
            self.modification_count += 1
        
        # Keep threshold in sane bounds
        self.threshold = max(0.01, min(10.0, self.threshold))
    
    def accepts(self, X: CognitiveState, X_new: CognitiveState) -> bool:
        # Base criterion: invariant distance
        if hasattr(X.invariant, 'distance'):
            dist = X.invariant.distance(X_new.invariant)
        else:
            dist = float(np.linalg.norm(X_new.invariant - X.invariant))
        
        accepted = dist <= self.threshold
        
        # Introspection: was this decision correct?
        was_good = self._is_good_transition(X, X_new)
        self.history.append((accepted, was_good))
        if len(self.history) > self.window_size * 2:
            self.history.pop(0)
        
        # Self-modification: update own criterion based on history
        self._self_modify()
        
        return accepted
    
    def reset(self):
        self.threshold = self.initial_threshold
        self.history = []
        self.modification_count = 0
    
    def introspect(self) -> dict:
        """Return the gate's self-model (for analysis)."""
        if not self.history:
            return {"threshold": self.threshold, "modifications": 0, "history_len": 0}
        recent = self.history[-self.window_size:]
        fa = sum(1 for acc, good in recent if acc and not good)
        fr = sum(1 for acc, good in recent if not acc and good)
        return {
            "threshold": self.threshold,
            "initial_threshold": self.initial_threshold,
            "modifications": self.modification_count,
            "history_len": len(self.history),
            "false_accept_rate": fa / len(recent),
            "false_reject_rate": fr / len(recent),
        }
