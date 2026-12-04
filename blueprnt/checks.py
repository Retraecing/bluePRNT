# check_* fns: print ✅ or a specific hint. ret None so notebooks don't echo True/False. never raise on learner input
__all__ = [
    "check_average", "check_double", "check_count_vowels",
    "check_clean", "check_mean_mass",
    "check_split", "check_accuracy",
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
