# check_* fns: print ✅ or a specific hint. ret None so notebooks don't echo True/False. never raise on learner input
__all__ = [
    "check_average", "check_double", "check_count_vowels",
    "check_clean", "check_mean_mass",
    "check_split", "check_accuracy",
    "check_mse", "check_trained",
    "check_sigmoid", "check_decide",
]


def _ok(msg="nice, that's right!"):
    print("✅ " + msg)


def _hint(msg):
    print("💡 not yet: " + msg)


def _close(a, b, tol=1e-6):
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return False


def _call(fn, *args):
    # run learner fn; ret (val, err msg)
    try:
        return fn(*args), None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"


# --- module 00 ---

def check_average(average, temps):
    if average is None:
        return _hint("average is still None. replace None with your calculation.")
    if _close(average, sum(temps)):
        return _hint("that's the total. divide it by how many numbers there are (len(temps)).")
    if _close(average, len(temps)):
        return _hint("that's how many numbers there are. add them up first, then divide.")
    if _close(average, sum(temps) / len(temps)):
        return _ok(f"the average is {average:.1f}.")
    return _hint(f"expected {sum(temps) / len(temps):.1f} but got {average}. add all the numbers, then divide by len(temps).")


def check_double(double):
    if not callable(double):
        return _hint("double should be a function. start with: def double(x):")
    for x in [3, -2, 0.5]:
        got, err = _call(double, x)
        if err:
            return _hint(f"double({x}) gave an error: {err}")
        if got is None:
            return _hint(f"double({x}) gave back None. did you forget the word return?")
        if not _close(got, 2 * x):
            return _hint(f"double({x}) should be {2 * x}, but your function gave {got}.")
    return _ok()


def check_count_vowels(count_vowels):
    if not callable(count_vowels):
        return _hint("count_vowels should be a function. start with: def count_vowels(word):")
    cases = {"banana": 3, "sky": 0, "Education": 5, "AEIOU": 5}
    for word, want in cases.items():
        got, err = _call(count_vowels, word)
        if err:
            return _hint(f'count_vowels("{word}") gave an error: {err}')
        if got is None:
            return _hint("your function gave back None. did you forget return?")
        if got != want:
            if word.lower() != word and got == sum(c in "aeiou" for c in word):
                return _hint(f'count_vowels("{word}") gave {got}, but it should be {want}. capital letters count too: try word.lower().')
            return _hint(f'count_vowels("{word}") should be {want}, but your function gave {got}.')
    return _ok()


# --- module 01 ---

def check_clean(df_clean, df):
    if df_clean is None:
        return _hint("df_clean is still None. try df.dropna().")
    if not hasattr(df_clean, "isna"):
        return _hint("df_clean should be a table (a DataFrame). try df.dropna().")
    if len(df_clean) == len(df):
        return _hint("nothing was removed. dropna() gives back a new table: did you store it in df_clean?")
    if df_clean.isna().any().any():
        return _hint("there are still empty cells. use dropna() with no arguments to remove every row with a gap.")
    if len(df_clean) != len(df.dropna()):
        return _hint(f"expected {len(df.dropna())} rows but got {len(df_clean)}. did you remove extra rows?")
    return _ok(f"{len(df) - len(df_clean)} rows with gaps removed, {len(df_clean)} left.")


def check_mean_mass(means, df_clean):
    want = df_clean.groupby("species")["body_mass_g"].mean()
    if means is None:
        return _hint("means is still None.")
    if not hasattr(means, "index"):
        if _close(means, df_clean["body_mass_g"].mean(), 0.5):
            return _hint("that's one average for all penguins. use groupby('species') first.")
        return _hint("means should be one number per species. try df_clean.groupby('species')['body_mass_g'].mean()")
    try:
        if all(_close(means[s], want[s], 0.5) for s in want.index):
            return _ok("Gentoo penguins are the heaviest on average.")
        if all(_close(means[s], df_clean.groupby("species")["body_mass_g"].median()[s], 0.5) for s in want.index):
            return _hint("those are medians (middle values). use .mean() for the average.")
    except (KeyError, TypeError):
        return _hint("means should have one entry per species, with species names as labels. did you group by 'species'?")
    return _hint("the numbers don't match. check you picked the 'body_mass_g' column and used .mean().")


# --- module 02 ---

def check_split(X_train, X_test, y_train, y_test):
    if any(v is None for v in (X_train, X_test, y_train, y_test)):
        return _hint("one of the four pieces is still None. train_test_split gives back four things.")
    if getattr(y_train, "ndim", 1) != 1 or getattr(X_train, "ndim", 2) != 2:
        return _hint("X and y look swapped. the order is X_train, X_test, y_train, y_test.")
    if len(X_train) != len(y_train) or len(X_test) != len(y_test):
        return _hint("X and y parts have different lengths. check the order: X_train, X_test, y_train, y_test.")
    frac = len(X_test) / (len(X_train) + len(X_test))
    if len(X_test) > len(X_train):
        return _hint("the test set is bigger than the training set. did you swap X_train and X_test?")
    if not 0.15 <= frac <= 0.35:
        return _hint(f"the test set is {frac:.0%} of the data. use test_size=0.25.")
    return _ok(f"{len(X_train)} penguins to learn from, {len(X_test)} kept aside for testing.")


def check_accuracy(acc, model, X_test, y_test):
    from sklearn.exceptions import NotFittedError

    try:
        real = model.score(X_test, y_test)
    except NotFittedError:
        return _hint("the model hasn't learned yet. call model.fit(X_train, y_train) before predicting.")
    if acc is None:
        return _hint("acc is still None.")
    if not _close(acc, real, 1e-3):
        if _close(acc, real * 100, 0.1):
            return _hint("that's a percentage. keep it as a fraction between 0 and 1.")
        if not 0 <= float(acc) <= 1:
            return _hint("accuracy is a fraction between 0 and 1.")
        if _close(acc, 1 / 3, 0.05):
            return _hint(f"{acc:.2f} is random guessing for 3 classes. did you fit before predicting?")
        return _hint("your number doesn't match the test accuracy. compare model.predict(X_test) with y_test.")
    return _ok(f"test accuracy is {acc:.2f}.")


# --- module 03 ---

def check_mse(fn):
    import numpy as np

    t, p = np.array([1.0, 2.0, 3.0]), np.array([1.0, 2.0, 5.0])  # right answer: 4/3
    got, err = _call(fn, t, p)
    if err:
        return _hint(f"your function crashed: {err}")
    if got is None:
        return _hint("mse gave back None. end it with return and your calculation.")
    if _close(got, 4):
        return _hint("that's the total of the squared differences. take the mean instead (.mean()).")
    if _close(got, (4 / 3) ** 0.5):
        return _hint("that's the square root. mean squared error stops before the square root.")
    if _close(got, 2 / 3) or _close(got, -2 / 3):
        return _hint("square each difference before averaging, so misses above and below don't cancel out.")
    if not _close(got, 4 / 3):
        return _hint("for true [1, 2, 3] and guesses [1, 2, 5] the answer should be 1.33. subtract, square, then mean.")
    return _ok("mse([1, 2, 3], [1, 2, 5]) = 1.33: only the last guess is off, by 2, and 2 squared is 4, over 3 points.")


def check_trained(w, b, x, y):
    import numpy as np

    best_w, best_b = np.polyfit(x, y, 1)
    loss = lambda w_, b_: float(((y - (w_ * x + b_)) ** 2).mean())
    try:
        w, b = float(w), float(b)
    except (TypeError, ValueError):
        return _hint("w and b should be single numbers.")
    if w == 0 and b == 0:
        return _hint("w and b are still 0. inside the loop, update them: w = w - lr * dw (and the same for b).")
    if not (np.isfinite(w) and np.isfinite(b)) or abs(w) > 1e6 or abs(b) > 1e6:
        return _hint("w and b blew up to huge numbers. subtract the step (w = w - lr * dw) and keep lr at 0.02.")
    if loss(w, b) > loss(best_w, best_b) * 1.05:
        if loss(w, b) > loss(0, 0):
            return _hint("the loss went up, not down. you need w = w - lr * dw: the minus sign walks downhill.")
        return _hint("going the right way, but not at the bottom yet. run all 1000 steps with lr = 0.02.")
    return _ok(f"w = {w:.2f}, b = {b:.2f}. the data was made with 3 and 4; the noise moves the best line a little.")


# --- module 04 ---

def check_sigmoid(fn):
    import numpy as np

    z = np.array([-2.0, 0.0, 2.0])
    want = 1 / (1 + np.exp(-z))
    got, err = _call(fn, z)
    if err:
        if "only" in err or "size-1" in err or "length-1" in err:
            return _hint("math.exp only takes one number. use np.exp so it works on a whole array at once.")
        return _hint(f"your function crashed: {err}")
    if got is None:
        return _hint("sigmoid gave back None. end it with return and your calculation.")
    try:
        got = np.asarray(got, dtype=float)
    except (TypeError, ValueError):
        return _hint("sigmoid should give back numbers.")
    if got.shape != want.shape:
        return _hint("give back one answer per input number: use np.exp on the whole array, no loop needed.")
    if np.allclose(got, 1 - want):
        return _hint("it's flipped: big inputs should give answers near 1. use np.exp(-z), with the minus sign.")
    if np.allclose(got, np.exp(z)) or np.allclose(got, np.exp(-z)):
        return _hint("close! the formula is 1 / (1 + np.exp(-z)). don't forget the 1 + on the bottom.")
    if not np.allclose(got, want):
        return _hint("sigmoid(0) should be 0.5 and sigmoid(2) about 0.88. the formula is 1 / (1 + np.exp(-z)).")
    return _ok("sigmoid(-2), sigmoid(0), sigmoid(2) = 0.12, 0.5, 0.88. any number goes in, a value between 0 and 1 comes out.")


def check_decide(fn):
    tests = [(0.9, "Chinstrap"), (0.1, "Adelie"), (0.51, "Chinstrap"), (0.49, "Adelie")]
    got = []
    for p, _ in tests:
        g, err = _call(fn, p)
        if err:
            return _hint(f"your function crashed: {err}")
        got.append(g)
    if all(g is None for g in got):
        return _hint("decide gave back None. use return to hand back the species name.")
    if any(isinstance(g, bool) for g in got):
        return _hint("give back the species name as text, \"Chinstrap\" or \"Adelie\", not True or False.")
    if got == ["Adelie", "Chinstrap", "Adelie", "Chinstrap"]:
        return _hint("it's flipped: a high probability of Chinstrap should give \"Chinstrap\".")
    if got[:2] == ["Chinstrap", "Adelie"] and got[2:] != ["Chinstrap", "Adelie"]:
        return _hint("right idea, but the cut-off is 0.5: 0.51 should be Chinstrap and 0.49 Adelie.")
    if got != [w for _, w in tests]:
        return _hint("decide(0.9) should give \"Chinstrap\" and decide(0.1) \"Adelie\". check the spelling too.")
    return _ok("above 0.5 means Chinstrap, below means Adelie. the boundary is exactly where the model is 50/50.")
