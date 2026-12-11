import numpy as np

# Exploratory feasibility search in the restricted slice P_i(e)=P_i^*+e^2 V_i.
# This is NOT a proof of infeasibility: random search can miss narrow chambers
# and does not cover nonzero first-order perturbations U_i.

P0 = np.array([
    [-1.,  0.], [1., 0.], [0., 0.], [2., 2.], [0., 0.],
    [0.,  0.], [0., 0.], [1., -1.], [-1., 1.]
])
PAIRS = [(i, j) for i in range(1, 9) for j in range(i + 2, 9)]

def determinants_batch(V, delta):
    P = P0[None, :, :] + delta * V

    def cross(a, b):
        return a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]

    result = []
    for i, j in PAIRS:
        A, B = P[:, i-1], P[:, i]
        C, D = P[:, j-1], P[:, j]
        result.append(np.stack([
            cross(B-A, C-A), cross(B-A, D-A),
            cross(D-C, A-C), cross(D-C, B-C)
        ], axis=1))
    return np.stack(result, axis=1)

def main(seed=20261211, batches=100, batch_size=10000, delta=1e-5):
    rng = np.random.default_rng(seed)
    best_score, best_V, best_failures = -1, None, None
    for _ in range(batches):
        Vs = rng.normal(size=(batch_size, 9, 2)) * 100
        d = determinants_batch(Vs, delta)
        first = d[:, :, 0] * d[:, :, 1] < 0
        second = d[:, :, 2] * d[:, :, 3] < 0
        scores = first.sum(axis=1) + second.sum(axis=1)
        idx = int(np.argmax(scores))
        if int(scores[idx]) > best_score:
            best_score = int(scores[idx])
            best_V = Vs[idx].copy()
            best_failures = [
                (PAIRS[k], bool(first[idx, k]), bool(second[idx, k]))
                for k in range(len(PAIRS))
                if not (first[idx, k] and second[idx, k])
            ]
        if best_score == 42:
            break
    print(f"best of {batches*batch_size} trials: {best_score}/42 tests")
    print("failing pair tests:", best_failures)
    print("V witness candidate:")
    print(np.array2string(best_V, precision=8, suppress_small=True))
    print("Interpretation: exploratory only; absence of a witness is not a theorem.")

if __name__ == "__main__":
    main()
