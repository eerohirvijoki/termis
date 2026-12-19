"""
3D hard-sphere gas simulation with a cell-linked spatial grid.

Units are reduced/dimensionless: particle mass is 1.0, and positions,
velocities and time are expressed in mutually consistent arbitrary units.

The integrator is a discrete-time, event-overlap method (not an exact
event-driven hard-sphere solver). Choose dt small enough that particles
do not travel a substantial fraction of a diameter in one step.
"""
from __future__ import annotations

from itertools import product
import numpy as np


class HardSphereGas3D:
    """Elastic hard-sphere gas in a cubic box with specular wall reflections."""

    def __init__(
        self,
        n_particles: int = 10_000,
        radius: float = 0.01,
        dt: float = 0.001,
        initial_velocity_mode: str = "random",
        initial_velocity: float = 1.0,
        box_size: float = 1.0,
        seed: int | None = 1234,
        collision_iterations: int = 2,
    ):
        if n_particles < 2:
            raise ValueError("n_particles must be at least 2.")
        if radius <= 0 or box_size <= 2 * radius:
            raise ValueError("Require radius > 0 and box_size > 2*radius.")
        if dt <= 0 or initial_velocity < 0:
            raise ValueError("dt must be positive and initial_velocity nonnegative.")
        if initial_velocity_mode not in {"random", "uniform"}:
            raise ValueError("initial_velocity_mode must be 'random' or 'uniform'.")
        self.n = int(n_particles)
        self.radius = float(radius)
        self.diameter = 2.0 * self.radius
        self.dt = float(dt)
        self.box_size = float(box_size)
        self.collision_iterations = max(1, int(collision_iterations))
        self.rng = np.random.default_rng(seed)
        self.time = 0.0
        self.steps = 0

        self.positions = self._initial_positions()
        self.velocities = self._initial_velocities(
            initial_velocity_mode, float(initial_velocity)
        )
        self._cell_size = self.diameter
        # A half-neighbour stencil: one cell plus 13 forward neighbours.
        self._forward_offsets = [
            (dx, dy, dz)
            for dx, dy, dz in product((-1, 0, 1), repeat=3)
            if (dx, dy, dz) > (0, 0, 0)
        ]

    def _initial_positions(self) -> np.ndarray:
        """Place one particle per lattice cell, with a random offset."""
        max_per_axis = int(self.box_size // self.diameter)
        side = min(int(np.ceil(self.n ** (1 / 3))), max_per_axis)
        if side < 1 or side**3 < self.n:
            raise ValueError(
                "Too many particles for this radius and box size. "
                "Reduce n_particles/radius or increase box_size."
            )
        cell = self.box_size / side
        if cell + 1e-14 < self.diameter:
            raise ValueError("Initial packing is too dense for non-overlapping placement.")
        ids = self.rng.choice(side**3, size=self.n, replace=False)
        ix = ids // (side * side)
        iy = (ids // side) % side
        iz = ids % side
        lower = np.column_stack((ix, iy, iz)).astype(float) * cell
        # Keeping each centre at least r from every cell face guarantees
        # that centres in different lattice cells are at least 2r apart.
        span = max(0.0, cell - self.diameter)
        return lower + self.radius + self.rng.random((self.n, 3)) * span

    def _initial_velocities(self, mode: str, value: float) -> np.ndarray:
        if mode == "uniform":
            # A common translational velocity: no relative motion, hence no
            # collisions or thermalisation in an otherwise isolated gas.
            v = np.zeros((self.n, 3), dtype=float)
            v[:, 0] = value
            return v
        directions = self.rng.normal(size=(self.n, 3))
        norms = np.linalg.norm(directions, axis=1)
        directions /= norms[:, None]
        return value * directions

    def _cell_groups(self):
        """Return occupied cell coordinates mapped to particle-index arrays."""
        coords = np.floor(self.positions / self._cell_size).astype(np.int32)
        ncell = int(np.ceil(self.box_size / self._cell_size))
        coords = np.clip(coords, 0, ncell - 1)
        order = np.lexsort((coords[:, 2], coords[:, 1], coords[:, 0]))
        sorted_coords = coords[order]
        starts = np.r_[0, 1 + np.flatnonzero(np.any(np.diff(sorted_coords, axis=0), axis=1))]
        ends = np.r_[starts[1:], self.n]
        groups = {}
        for a, b in zip(starts, ends):
            key = tuple(int(x) for x in sorted_coords[a])
            groups[key] = order[a:b]
        return groups

    def _candidate_pairs(self):
        groups = self._cell_groups()
        pairs_i, pairs_j = [], []
        for key, ids in groups.items():
            m = len(ids)
            if m > 1:
                a, b = np.triu_indices(m, 1)
                pairs_i.append(ids[a])
                pairs_j.append(ids[b])
            x, y, z = key
            for dx, dy, dz in self._forward_offsets:
                other = groups.get((x + dx, y + dy, z + dz))
                if other is not None:
                    pairs_i.append(np.repeat(ids, len(other)))
                    pairs_j.append(np.tile(other, len(ids)))
        if not pairs_i:
            empty = np.empty(0, dtype=np.int32)
            return empty, empty
        return np.concatenate(pairs_i), np.concatenate(pairs_j)

    def _reflect_walls(self):
        """Reflect positions and velocity components, including multi-wall overshoots."""
        lo, hi = self.radius, self.box_size - self.radius
        width = hi - lo
        q = (self.positions - lo) / width
        qmod = np.mod(q, 2.0)
        reflected = qmod > 1.0
        self.positions[:] = lo + np.where(reflected, 2.0 - qmod, qmod) * width
        self.velocities[reflected] *= -1.0

    def _resolve_particle_collisions(self):
        """Resolve overlapping pairs; sequential impulses conserve pair momentum/energy."""
        total = 0
        for _ in range(self.collision_iterations):
            ii, jj = self._candidate_pairs()
            if len(ii) == 0:
                break
            delta = self.positions[ii] - self.positions[jj]
            dist2 = np.einsum("ij,ij->i", delta, delta)
            hit = dist2 < self.diameter**2
            if not np.any(hit):
                break
            hit_i, hit_j = ii[hit], jj[hit]
            # Resolve only actual overlaps, one pair at a time. This avoids
            # applying simultaneous impulses to a particle in several contacts.
            for i, j in zip(hit_i, hit_j):
                d = self.positions[i] - self.positions[j]
                d2 = float(np.dot(d, d))
                if d2 >= self.diameter**2:
                    continue
                if d2 < 1e-24:
                    d = self.rng.normal(size=3)
                    d2 = float(np.dot(d, d))
                distance = np.sqrt(d2)
                normal = d / distance
                overlap = self.diameter - distance
                self.positions[i] += 0.5 * overlap * normal
                self.positions[j] -= 0.5 * overlap * normal
                relative = self.velocities[i] - self.velocities[j]
                vn = float(np.dot(relative, normal))
                if vn < 0.0:
                    impulse = vn * normal
                    self.velocities[i] -= impulse
                    self.velocities[j] += impulse
                total += 1
            self._reflect_walls()
        return total

    def step(self) -> int:
        """Advance one time step; return the number of overlaps processed."""
        self.positions += self.velocities * self.dt
        self._reflect_walls()
        collisions = self._resolve_particle_collisions()
        self.time += self.dt
        self.steps += 1
        return collisions

    def run(self, n_steps: int, sample_every: int = 1):
        """Run n_steps and yield (step, time, positions copy, velocities copy)."""
        if n_steps < 0 or sample_every < 1:
            raise ValueError("n_steps must be nonnegative and sample_every >= 1.")
        for k in range(n_steps):
            self.step()
            if (k + 1) % sample_every == 0:
                yield (
                    self.steps,
                    self.time,
                    self.positions.copy(),
                    self.velocities.copy(),
                )

    @property
    def speeds(self) -> np.ndarray:
        return np.linalg.norm(self.velocities, axis=1)

    @property
    def kinetic_energy(self) -> float:
        return 0.5 * float(np.einsum("ij,ij->", self.velocities, self.velocities))

    @property
    def temperature(self) -> float:
        """Kinetic temperature in 3D, T = 2<K>/3N (mass and k_B set to 1)."""
        return 2.0 * self.kinetic_energy / (3.0 * self.n)

    @property
    def momentum(self) -> np.ndarray:
        return self.velocities.sum(axis=0)

    def maxwell_speed_pdf(self, speed: np.ndarray | float) -> np.ndarray:
        """3D Maxwell speed density for the current kinetic temperature (m=k_B=1)."""
        t = self.temperature
        v = np.asarray(speed, dtype=float)
        if t <= 0:
            return np.zeros_like(v)
        return 4.0 * np.pi * (1.0 / (2.0 * np.pi * t)) ** 1.5 * v**2 * np.exp(
            -v**2 / (2.0 * t)
        )
