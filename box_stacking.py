from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class OrientedBox:
    # Represents a single orientation of a box with a fixed base (w x d) and height h
    w: float  # base width
    d: float  # base depth
    h: float  # height

    def __post_init__(self) -> None:
        # Ensure width >= depth so (w, d) and (d, w) are not treated as different
        if self.d > self.w:
            self.w, self.d = self.d, self.w


def max_stack_height(boxes: List[Tuple[float, float, float]]) -> float:
    """
    Compute the maximum stack height for a list of box types

    Each input box is given as (h, w, d)
    Box A can be placed on box B only if B.w > A.w and B.d > A.d  (strictly larger base in both dimensions)

    Returns the maximum achievable stack height.
    """
    oriented: List[OrientedBox] = []

    # Generate all 3 orientations for each box (h, w, d)
    for (h, w, d) in boxes:
        if h <= 0 or w <= 0 or d <= 0:
            raise ValueError("All box dimensions must be positive.")

        # orientation 1: base w x d, height h
        oriented.append(OrientedBox(w, d, h))
        # orientation 2: base h x d, height w
        oriented.append(OrientedBox(h, d, w))
        # orientation 3: base h x w, height d
        oriented.append(OrientedBox(h, w, d))

    if not oriented:
        return 0.0

    # Sort by base area (w * d) descending, then width, then depth descending
    # This ensures that when we are at i, all potential boxes that can be below i are before it
    oriented.sort(key=lambda b: (b.w * b.d, b.w, b.d), reverse=True)

    m = len(oriented)
    # DP: maxH[i] = best height of a stack ending with oriented[i] on top
    maxH = [b.h for b in oriented]

    for i in range(m):
        for j in range(i):
            # box j can be directly under box i if its base is strictly larger
            if oriented[j].w > oriented[i].w and oriented[j].d > oriented[i].d:
                candidate_height = maxH[j] + oriented[i].h
                if candidate_height > maxH[i]:
                    maxH[i] = candidate_height

    return max(maxH)