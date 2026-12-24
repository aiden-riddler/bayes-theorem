import numpy as np

def bayes(prior, p_e_given_h, p_e_given_not_h):
    p_h_given_e = (p_e_given_h * prior) / (p_e_given_h * prior + p_e_given_not_h * (1-prior))
    return p_h_given_e

rng = np.random.default_rng(seed=42)

N = 100_000

# --- setup ---
prior = 1/3
bayes(prior, p_e_given_h = 1, p_e_given_not_h = 0)

