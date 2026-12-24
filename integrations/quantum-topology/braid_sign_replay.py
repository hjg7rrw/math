#!/usr/bin/env python3
"""Independent finite property screen of R0001's Artin-action sign algorithm.

Not a Lean compiler, proof, or performance claim. Signed one-based integers
represent letters; free reduction is performed after each composition rather
than only at the end. Invalid braid-word inputs are refused.
"""
from collections import Counter
from itertools import product
import json
import random
import sys


def free_reduce(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inv(word):
    return tuple(-x for x in reversed(word))


def action(generator, x):
    i, j = abs(generator), abs(x)
    e = 1 if x > 0 else -1
    if generator > 0:
        if j == i:
            return (i, e * (i + 1), -i)
        if j == i + 1:
            return (e * i,)
    else:
        if j == i:
            return (e * (i + 1),)
        if j == i + 1:
            return (-(i + 1), e * i, i + 1)
    return (x,)


def images(n, word):
    if n < 1 or any(not 1 <= abs(g) < n for g in word):
        raise ValueError("invalid braid word")
    out = []
    for j in range(1, n + 1):
        image = (j,)
        for g in reversed(word):
            image = free_reduce(y for x in image for y in action(g, x))
        out.append(image)
    return tuple(out)


def sign(n, word):
    for j, image in enumerate(images(n, word), 1):
        if image != (j,):
            return 1 if image[-1] == -j else -1
    return 0


def multiply(a, b):
    p, q, r, s = a
    t, u, v, w = b
    return p*t+q*v, p*u+q*w, r*t+s*v, r*u+s*w


def b3_matrix(word):
    # Matrices obey the braid relation. A nonidentity image is a
    # necessary-condition falsifier for triviality, not a complete oracle.
    m = (1, 0, 0, 1)
    table = {1: (1, 1, 0, 1), -1: (1, -1, 0, 1),
             2: (1, 0, -1, 1), -2: (1, 0, 1, 1)}
    for g in word:
        m = multiply(m, table[g])
    return m


def run(classifier=sign):
    counts = Counter()
    failures = []
    def check(label, condition, witness):
        counts[label] += 1
        if not condition and len(failures) < 20:
            failures.append((label, witness))

    for n in (2, 3, 4):
        alphabet = tuple(g for i in range(1, n) for g in (i, -i))
        for length in range(6):
            for w in product(alphabet, repeat=length):
                s = classifier(n, w)
                exponent = sum(1 if g > 0 else -1 for g in w)
                check("inverse", s == -classifier(n, inv(w)), (n, w))
                check("nonzero_exponent_not_identity", exponent == 0 or s != 0, (n, w))
                if n == 2:
                    expected = (exponent > 0) - (exponent < 0)
                    check("B2_exact_integer_oracle", s == expected, w)
                if n == 3:
                    check("B3_matrix_nonidentity_not_trivial",
                          b3_matrix(w) == (1, 0, 0, 1) or s != 0, w)
                if w:
                    least = min(map(abs, w))
                    eligible = [g for g in w if abs(g) == least]
                    if all(g > 0 for g in eligible):
                        check("syntactic_sigma_positive", s == 1, (n, w))
                    if all(g < 0 for g in eligible):
                        check("syntactic_sigma_negative", s == -1, (n, w))

    for seed in (42, 43, 44):
        rng = random.Random(seed)
        for _ in range(500):
            n = rng.randint(3, 7)
            alphabet = tuple(g for i in range(1, n) for g in (i, -i))
            p = tuple(rng.choice(alphabet) for _ in range(rng.randrange(6)))
            q = tuple(rng.choice(alphabet) for _ in range(rng.randrange(6)))
            i = rng.randint(1, n-2)
            g = rng.choice(alphabet)
            check("contextual_braid_relation",
                  classifier(n, p+(i,i+1,i)+q) ==
                  classifier(n, p+(i+1,i,i+1)+q), (n,p,i,q))
            check("contextual_cancellation",
                  classifier(n, p+(g,-g)+q) == classifier(n,p+q), (n,p,g,q))
            if n >= 4:
                j = rng.randint(3,n-1)
                check("contextual_commutation",
                      classifier(n,p+(1,j)+q) == classifier(n,p+(j,1)+q),
                      (n,p,j,q))
            check("word_inverse_identity", classifier(n,p+inv(p)) == 0, (n,p))
    return {"status": "PASS" if not failures else "FAIL",
            "checks": dict(counts), "total_checks": sum(counts.values()),
            "first_failures": failures, "seeds": [42,43,44]}


if __name__ == "__main__":
    positive = run()
    # Mutations deliberately reverse orientation and collapse every word to zero.
    reversed_sign = run(lambda n,w: -sign(n,w))
    zero_sign = run(lambda n,w: 0)
    result = {"baseline": positive,
              "mutation_reversed_sign_detected": reversed_sign["status"] == "FAIL",
              "mutation_zero_sign_detected": zero_sign["status"] == "FAIL",
              "scope": "finite independent implementation; no universal proof"}
    print(json.dumps(result, indent=2))
    sys.exit(0 if positive["status"] == "PASS" and
             result["mutation_reversed_sign_detected"] and
             result["mutation_zero_sign_detected"] else 1)
