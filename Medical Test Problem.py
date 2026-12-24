"""
    Medical test.
    A disease affects 1% of a population.
    A test detects it 95% of the time when present (sensitivity) and gives a false positive 5% of the time when absent.
    If a person tests positive, what is the probability that they have the disease?

"""
import numpy as np


def bayes(prior, p_e_given_h, p_e_given_not_h):
    p_h_given_e = (p_e_given_h * prior) / (p_e_given_h * prior + p_e_given_not_h * (1-prior))
    return p_h_given_e

print(f'Probability they have the disease: {bayes(0.01, 0.95, 0.05) * 100:.2f}%')

"""
    Generate 1,000,000 people, assign disease with probability 0.01, 
    generate test results, and compute the fraction of positive testers who have the disease. 
    Compare with your analytic answer.
"""

rng = np.random.default_rng(seed=42)
prior = 0.01
sensitivity = 0.95        # P(+ | disease)
false_positive_rate = 0.05     # P(+ | no disease)

N = 1_000_000
has_disease = rng.random(N) < prior

p_positive = np.where(has_disease, sensitivity, false_positive_rate)
test_positive = rng.random(N) < p_positive

n_positive = test_positive.sum()
n_true_positive = (test_positive & has_disease).sum()
fraction = n_true_positive / n_positive

print(f"People:                {N:,}")
print(f"With disease:          {has_disease.sum():,} ({has_disease.mean()*100:.2f}%)")
print(f"Tested positive:       {n_positive:,}")
print(f"True positives:        {n_true_positive:,}")
print(f"P(disease | positive): {fraction*100:.2f}%")