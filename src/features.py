"""Feature extraction utilities for BACPRO-ML (CPU-friendly, no stdout spam)."""

from collections import Counter
import numpy as np


def kmer_counts(seq: str, k: int) -> dict:
    """Return normalized k-mer frequencies for a DNA sequence."""
    seq = seq.upper()
    total = len(seq) - k + 1
    if total <= 0:
        return {}
    counts = Counter(seq[i:i + k] for i in range(total))
    return {kmer: count / total for kmer, count in counts.items()}


def gc_content(seq: str) -> float:
    """Compute global GC content fraction."""
    seq = seq.upper()
    if not seq:
        return 0.0
    return (seq.count("G") + seq.count("C")) / len(seq)


def shannon_entropy(seq: str) -> float:
    """Compute nucleotide Shannon entropy."""
    seq = seq.upper()
    if not seq:
        return 0.0
    counts = Counter(seq)
    probs = np.array([c / len(seq) for c in counts.values()], dtype=float)
    return float(-np.sum(probs * np.log2(probs + 1e-12)))


def longest_homopolymer(seq: str) -> float:
    """Return longest consecutive run of identical bases normalized by length."""
    seq = seq.upper()
    if not seq:
        return 0.0
    max_run = cur_run = 1
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            cur_run += 1
            if cur_run > max_run:
                max_run = cur_run
        else:
            cur_run = 1
    return max_run / len(seq)


def extract_basic_features(sequences) -> list[dict]:
    """Extract core interpretable features for a list/iterable of DNA sequences."""
    feature_rows = []
    for seq in sequences:
        row = {
            "gc_content": gc_content(seq),
            "shannon_entropy": shannon_entropy(seq),
            "longest_homopolymer": longest_homopolymer(seq),
        }
        for k in (1, 2, 3):
            for kmer, val in kmer_counts(seq, k).items():
                row[f"k{k}_{kmer}"] = val
        feature_rows.append(row)
    return feature_rows
