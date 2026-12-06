# check_* fns: print ✅ or a specific hint. ret None so notebooks don't echo True/False. never raise on learner input
__all__ = [
    "check_average", "check_double", "check_count_vowels",
    "check_clean", "check_mean_mass",
    "check_split", "check_accuracy",
    "check_mse", "check_trained",
    "check_sigmoid", "check_decide",
    "check_fahrenheit", "check_describe", "check_biggest", "check_mean_of",
    "check_filter", "check_ratio", "check_longest_flipper",
    "check_wrong", "check_knn", "check_scaled",
    "check_numeric_grad", "check_prediction",
    "check_score", "check_log_loss",
    "check_poly_error", "check_best_degree", "check_precision_recall",
    "check_my_rule", "check_gini", "check_split_score", "check_vote",
    "check_relu", "check_neuron", "check_band_net", "check_n_params",
    "check_flatten", "check_closest", "check_drawing",
    "check_shares", "check_group_accuracy", "check_worst_group", "check_card",
    "check_pairs", "check_next_probs", "check_make_name",
    "check_plan", "check_tried", "check_test", "check_verdict",
    "completion_code",
]


_passed, _current = set(), [None]  # names of checks whose last run passed, in this python session


def _ok(msg="nice, that's right!"):
    if _current[0]:
        _passed.add(_current[0])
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
    except NameError as e:
        name = getattr(e, "name", None) or str(e)
        return None, (f"NameError: `{name}` is used in your function before it's made. make it first, "
                      f"with = or a loop like `for {name} in ...:`. if it comes from an earlier cell, run the cells above.")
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


def check_trained(w, b, x, y, note="the data was made with 3 and 4; the noise moves the best line a little."):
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
        return _hint("going the right way, but not at the bottom yet. run all the steps, with the learning rate the notebook gives.")
    return _ok(f"w = {w:.2f}, b = {b:.2f}. " + note)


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


# --- module 00, extra ---

def check_fahrenheit(fahrenheit):
    if not callable(fahrenheit):
        return _hint("fahrenheit should be a function. start with: def fahrenheit(c):")
    for c in [0, 100, -40, 21]:
        got, err = _call(fahrenheit, c)
        if err:
            return _hint(f"fahrenheit({c}) gave an error: {err}")
        if got is None:
            return _hint("your function gave back None. did you forget return?")
        if _close(got, c * 9 / 5):
            return _hint("almost: after multiplying by 9/5, add 32.")
        if _close(got, (c + 32) * 9 / 5):
            return _hint("the order matters: multiply by 9/5 first, then add 32. brackets can help: c * 9 / 5 + 32.")
        if not _close(got, c * 9 / 5 + 32):
            return _hint(f"fahrenheit({c}) should be {c * 9 / 5 + 32:g}, but your function gave {got}.")
    return _ok("0°C is 32°F and 100°C is 212°F. at -40 both scales agree!")


def check_describe(describe):
    if not callable(describe):
        return _hint("describe should be a function. start with: def describe(t):")
    cases = {5: "cold", 14: "cold", 15: "mild", 24: "mild", 25: "hot", 31: "hot"}
    for t, want in cases.items():
        got, err = _call(describe, t)
        if err:
            return _hint(f"describe({t}) gave an error: {err}")
        if got is None:
            return _hint(f"describe({t}) gave back None. every branch needs a return.")
        if got != want:
            if t in (15, 25):
                return _hint(f"describe({t}) should be \"{want}\". check the edges: is it < or <=?")
            return _hint(f"describe({t}) should be \"{want}\", but your function gave {got!r}.")
    return _ok("the edges are the tricky part: 15 is mild and 25 is hot.")


def check_biggest(biggest):
    if not callable(biggest):
        return _hint("biggest should be a function. start with: def biggest(numbers):")
    for nums in ([3, 9, 2], [-5, -2, -9], [7], [1, 4, 4, 0]):
        got, err = _call(biggest, list(nums))
        if err:
            return _hint(f"biggest({nums}) gave an error: {err}")
        if got is None:
            return _hint("your function gave back None. did you forget return?")
        if got != max(nums):
            if nums[0] < 0 and got == 0:
                return _hint("with all-negative numbers you got 0. start from the first number (numbers[0]), not from 0.")
            return _hint(f"biggest({nums}) should be {max(nums)}, but your function gave {got}.")
    return _ok("starting from the first item, not 0, is what makes negative numbers work.")


def check_mean_of(mean_of):
    if not callable(mean_of):
        return _hint("mean_of should be a function.")
    for nums in ([2, 4, 6], [10], [1, 2, 3, 4, 5, 6, 7, 8]):
        got, err = _call(mean_of, list(nums))
        if err:
            return _hint(f"mean_of({nums}) gave an error: {err}")
        if got is None:
            return _hint("mean_of gave back None. is the return inside the loop, or missing?")
        if not _close(got, sum(nums) / len(nums)):
            return _hint(f"mean_of({nums}) should be {sum(nums) / len(nums):g} but gave {got}. "
                         "read the function line by line: what does each line really do?")
    return _ok("fixed! dividing by len(numbers) works for any length of list, not just 7.")


# --- module 01, extra ---

def check_filter(heavy, df_clean):
    want = df_clean[df_clean["body_mass_g"] > 5000]
    if heavy is None:
        return _hint("heavy is still None.")
    if not hasattr(heavy, "columns"):
        return _hint("heavy should be a table of penguins. put the condition inside df_clean[ ... ].")
    if len(heavy) == len(df_clean[df_clean["body_mass_g"] >= 5000]) and len(heavy) != len(want):
        return _hint("use > (heavier than 5000), not >=.")
    if len(heavy) == len(df_clean[df_clean["body_mass_g"] < 5000]):
        return _hint("that's the light ones. flip the comparison: > 5000.")
    if len(heavy) != len(want):
        return _hint(f"expected {len(want)} penguins but got {len(heavy)}. try df_clean[df_clean['body_mass_g'] > 5000].")
    return _ok(f"{len(want)} penguins weigh over 5 kg, and {(want['species'] == 'Gentoo').mean():.0%} of them are Gentoo.")


def check_ratio(df_clean):
    if "bill_ratio" not in getattr(df_clean, "columns", []):
        return _hint("there's no bill_ratio column yet. make it with df_clean[\"bill_ratio\"] = ...")
    want = df_clean["bill_length_mm"] / df_clean["bill_depth_mm"]
    got = df_clean["bill_ratio"]
    if ((got - 1 / want).abs() < 1e-6).all():
        return _hint("it's upside down: divide length by depth, not depth by length.")
    if not ((got - want).abs() < 1e-6).all():
        return _hint("bill_ratio should be bill_length_mm divided by bill_depth_mm, for every row.")
    return _ok("a new feature made from two old ones. long, thin bills give a big ratio.")


def check_longest_flipper(answer, df_clean):
    want = df_clean.groupby("species")["flipper_length_mm"].mean().idxmax()
    if answer is None:
        return _hint("answer is still None. it should be a species name, as text.")
    if str(answer).strip().lower() != want.lower():
        return _hint("not that one. group by species, take the mean flipper length, and look for the biggest.")
    return _ok(f"{want}. .idxmax() gives the label of the biggest value, so code can answer the question for you.")


# --- module 02, extra ---

def check_wrong(n_wrong, preds, y_test):
    import numpy as np

    want = int((np.asarray(preds) != np.asarray(y_test)).sum())
    if n_wrong is None:
        return _hint("n_wrong is still None.")
    if _close(n_wrong, len(y_test) - want):
        return _hint("that's the number of right guesses. use != to count the wrong ones.")
    if not _close(n_wrong, want):
        return _hint("compare preds with y_test using !=, then .sum() counts the True values.")
    return _ok(f"{want} wrong out of {len(y_test)}. the table below shows which species got mixed up.")


def check_knn(fn, X_train, y_train):
    import numpy as np
    from sklearn.neighbors import KNeighborsClassifier

    Xa, ya = np.asarray(X_train, dtype=float), np.asarray(y_train)
    tests = Xa[::23][:6] + 0.5
    for k in (1, 5):
        ref = KNeighborsClassifier(n_neighbors=k).fit(Xa, ya)
        for row in tests:
            _, idx = ref.kneighbors(row[None, :])
            votes = np.unique(ya[idx[0]], return_counts=True)[1]
            if (votes == votes.max()).sum() > 1:
                continue  # a tied vote can fairly go either way: don't judge it
            got, err = _call(fn, row, Xa, ya, k)
            if err:
                return _hint(f"your function crashed: {err}")
            if got is None:
                return _hint("nearest_species gave back None. return the most common species among the k nearest.")
            if got != ref.predict(row[None, :])[0]:
                return _hint(f"with k = {k} your answer differs from sklearn's. sort by distance (np.argsort) and take the first k.")
    return _ok("same answers as sklearn. that's all kNN is: distances, sort, vote.")


def check_scaled(model, X_test, y_test):
    from sklearn.exceptions import NotFittedError

    steps = [type(s).__name__ for s in getattr(model, "named_steps", {}).values()]
    if "StandardScaler" not in steps:
        return _hint("model should be make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)).")
    try:
        acc = model.score(X_test, y_test)
    except NotFittedError:
        return _hint("the pipeline hasn't learned yet. call model.fit(X_train, y_train).")
    return _ok(f"test accuracy with scaling: {acc:.2f}. now every measurement gets a fair say in the distance.")


# --- module 03, extra ---

def check_numeric_grad(numeric_dw, x, y):
    h = 0.0001
    loss = lambda w_: float(((y - (w_ * x + 2.0)) ** 2).mean())
    want = (loss(1.0 + h) - loss(1.0)) / h
    if numeric_dw is None:
        return _hint("numeric_dw is still None.")
    if _close(numeric_dw, loss(1.0 + h) - loss(1.0), 1e-3):
        return _hint("you found how much the loss changed. now divide by h to get the slope.")
    if _close(numeric_dw, -want, 0.05):
        return _hint("right size, wrong sign: it's loss(w + h) minus loss(w), in that order.")
    if not _close(numeric_dw, want, 0.05):
        return _hint("work out mse at w + h and at w (both with b = 2), subtract, then divide by h.")
    return _ok(f"about {want:.1f}, the same as dw from the formula. the formula is just a fast, exact version of this nudge.")


def check_prediction(pred, w, b):
    if pred is None:
        return _hint("pred is still None. use the line: w * 12 + b.")
    if _close(pred, w * 12, 1e-6):
        return _hint("don't forget to add the intercept b.")
    if not _close(pred, w * 12 + b, 1e-3):
        return _hint("use your learned w and b: pred = w * 12 + b.")
    return _ok(f"about {pred:.1f}. the true rule (3 × 12 + 4) gives 40, so the line has learned it well.")


# --- module 04, extra ---

def check_score(z, model, X_test):
    import numpy as np

    first = np.asarray(X_test, dtype=float)[0]
    want = float(first @ model.coef_[0] + model.intercept_[0])
    if z is None:
        return _hint("z is still None.")
    if _close(z, want - model.intercept_[0], 1e-6):
        return _hint("close: add the intercept b (model.intercept_[0]) at the end.")
    if not _close(z, want, 1e-6):
        return _hint("z = w₁ × bill length + w₂ × bill depth + b, using model.coef_[0] and model.intercept_[0].")
    return _ok(f"z = {want:.2f}, so the sigmoid gives {1 / (1 + np.exp(-want)):.2f}: exactly what predict_proba says.")


def check_log_loss(fn):
    import math

    cases = [(0.9, True), (0.9, False), (0.5, True), (0.01, True)]
    for p, is_c in cases:
        got, err = _call(fn, p, is_c)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("log_loss_one gave back None.")
        want = -math.log(p if is_c else 1 - p)
        if _close(got, -want, 1e-6):
            return _hint("it's negative. put a minus sign in front: -np.log(...), so the loss is positive.")
        if not _close(got, want, 1e-6):
            return _hint("if it is a Chinstrap use -log(p); if not, use -log(1 - p).")
    return _ok("sure and right costs almost nothing (0.11); sure and wrong costs a lot (4.6 at 0.01).")


# --- module 05 ---

def check_poly_error(fn):
    import numpy as np

    rng = np.random.default_rng(3)
    xf, xe = rng.uniform(0, 1, 12), rng.uniform(0, 1, 8)
    yf, ye = np.sin(2 * np.pi * xf), np.sin(2 * np.pi * xe)
    for degree in (1, 3):
        want = float(((ye - np.polyval(np.polyfit(xf, yf, degree), xe)) ** 2).mean())
        got, err = _call(fn, degree, xf, yf, xe, ye)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("poly_error gave back None. end it with return and the mean squared error.")
        on_fit = float(((yf - np.polyval(np.polyfit(xf, yf, degree), xf)) ** 2).mean())
        if _close(got, on_fit, 1e-6) and not _close(on_fit, want, 1e-6):
            return _hint("that's the error on the points it was fitted to. predict and score on x_eval and y_eval instead.")
        if not _close(got, want, 1e-6):
            return _hint("fit with np.polyfit(x_fit, y_fit, degree), predict with np.polyval(coeffs, x_eval), then take the mse against y_eval.")
    return _ok("fit on one set, score on another: that's the whole trick for catching memorising.")


def check_best_degree(best_degree, degrees, val_errors):
    import numpy as np

    want = list(degrees)[int(np.argmin(val_errors))]
    if best_degree is None:
        return _hint("best_degree is still None.")
    if best_degree == list(degrees)[int(np.argmax(val_errors))]:
        return _hint("that's the worst one. use np.argmin (the smallest error), not np.argmax.")
    if best_degree == int(np.argmin(val_errors)) and best_degree != want:
        return _hint("np.argmin gives a position in the list. look that position up in degrees: degrees[...].")
    if best_degree != want:
        return _hint("pick the degree whose validation error is smallest.")
    return _ok(f"degree {want}. simple enough to follow the pattern, not so wiggly that it memorises the noise.")


def check_precision_recall(precision, recall):
    for fn, name in ((precision, "precision"), (recall, "recall")):
        if not callable(fn):
            return _hint(f"{name} should be a function.")
    p, err = _call(precision, 8, 2)
    if err:
        return _hint(f"precision crashed: {err}")
    r, err = _call(recall, 8, 4)
    if err:
        return _hint(f"recall crashed: {err}")
    if p is None or r is None:
        return _hint("one of your functions gave back None. both need a return.")
    if _close(p, 8 / 12) and _close(r, 0.8):
        return _hint("they're swapped: precision uses false positives (fp), recall uses false negatives (fn).")
    if _close(p, 2 / 10) or _close(r, 4 / 12):
        return _hint("upside down: the true positives go on top. precision = tp / (tp + fp).")
    if not _close(p, 0.8):
        return _hint("precision(8, 2) should be 0.8: of the 10 things the model flagged, 8 were right. tp / (tp + fp).")
    if not _close(r, 8 / 12):
        return _hint("recall(8, 4) should be 0.67: of the 12 real ones, the model found 8. tp / (tp + fn).")
    return _ok("precision: when it says yes, how often is it right? recall: of the real ones, how many did it find?")


# --- module 06 ---

def check_my_rule(fn, X_test, y_test):
    if not callable(fn):
        return _hint("my_rule should be a function.")
    got = []
    for row in X_test.itertuples():
        g, err = _call(fn, row)
        if err:
            return _hint(f"your rule crashed: {err}. read a measurement with penguin.flipper_length_mm.")
        got.append(g)
    if None in got:
        return _hint("for some penguins your rule gave back None. every path through the ifs needs a return.")
    acc = sum(g == s for g, s in zip(got, y_test)) / len(got)
    if acc < 0.85:
        return _hint(f"your rule gets {acc:.2f} right. look at the chart again: which flipper length splits off the Gentoos?")
    return _ok(f"your hand-written rule gets {acc:.2f} of the test penguins right. that's a decision tree, written by you.")


def check_gini(fn):
    for counts, want in (([50, 50], 0.5), ([100], 0.0), ([0, 30], 0.0), ([2, 1, 1], 0.625)):
        got, err = _call(fn, counts)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("gini gave back None. end it with return.")
        if _close(got, want):
            continue
        if _close(got, 1 - want):
            return _hint("that's the sum of the squared shares. gini is 1 minus that sum.")
        return _hint(f"gini({counts}) should be {want}. divide each count by the total to get its share, square, add up, then 1 minus.")
    return _ok("0 means a pure group (all one species); bigger means more mixed. [50, 50] is as mixed as two groups get: 0.5.")


def check_split_score(fn):
    for left, right, want in (([40, 0], [0, 60], 0.0), ([10, 10], [10, 10], 0.5), ([30, 10], [0, 60], 0.15)):
        got, err = _call(fn, left, right)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("split_score gave back None. end it with return.")
        if _close(got, 0.1875):
            return _hint("that's a plain average. weight each side by its size: a side with 60 penguins counts more than a side with 40.")
        if not _close(got, want):
            return _hint(f"split_score({left}, {right}) should be {want}. (size of left × gini(left) + size of right × gini(right)) / total.")
    return _ok("a perfect split scores 0. the tree tries every question and keeps the one with the lowest score.")


def check_vote(fn):
    for preds, want in ((["Adelie", "Gentoo", "Adelie"], "Adelie"), ([1, 0, 1, 1, 0], 1), (["Gentoo"], "Gentoo")):
        got, err = _call(fn, preds)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("vote gave back None. end it with return.")
        if got != want:
            return _hint(f"vote({preds}) should be {want!r}: the answer that appears most often.")
    return _ok("that's how a forest decides: every tree votes, and the most common answer wins.")


# --- module 07 ---

def check_relu(fn):
    for z, want in ((-2, 0), (0, 0), (3, 3), (0.5, 0.5)):
        got, err = _call(fn, z)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("relu gave back None. end it with return.")
        if not _close(got, want):
            if z < 0 and _close(got, z):
                return _hint(f"relu({z}) should be 0: negative numbers become 0.")
            return _hint(f"relu({z}) should be {want}: positive numbers pass through unchanged, negative ones become 0. try max(0, z).")
    return _ok("relu: negatives become 0, positives pass through. that one bend is what lets a network draw curves.")


def check_neuron(fn):
    for args, want in (((2, 1, 1, 1, 0.5), 3.5), ((1, 2, 0.5, -1, 1), 0.0), ((3, 0, 2, 5, -1), 5.0)):
        got, err = _call(fn, *args)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("neuron gave back None. end it with return.")
        x1, x2, w1, w2, b = args
        if _close(got, w1 * x1 + w2 * x2 + b) and not _close(got, want):
            return _hint("close: that's the weighted sum. now pass it through relu, so negatives become 0.")
        if _close(got, max(0, w1 * x1 + w2 * x2)) and not _close(got, want):
            return _hint("you've left out the bias. add b to the weighted sum before relu.")
        if not _close(got, want):
            return _hint(f"neuron{args} should be {want}: relu(w1 * x1 + w2 * x2 + b).")
    return _ok("multiply, add, bend. every neuron in every network does exactly this.")


def check_band_net(fn):
    for x, want in ((0, 0), (0.5, 0), (2, 1), (-3, 2)):
        got, err = _call(fn, x)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("band_net gave back None. end it with return.")
        if x == -3 and _close(got, 0):
            return _hint("the left side is missing. the second neuron, relu(-x - 1), switches on for x below -1.")
        if not _close(got, want):
            return _hint(f"band_net({x}) should be {want}: relu(x - 1) + relu(-x - 1).")
    return _ok("two neurons, each a single bend, together pick out both sides. no single straight cut could do that.")


def check_n_params(fn):
    for sizes, want, no_bias in (([2, 8, 1], 33, 24), ([2, 3, 1], 13, 9), ([2, 16, 16, 1], 337, 304)):
        got, err = _call(fn, sizes)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("n_params gave back None. end it with return.")
        if got == no_bias:
            return _hint("you've counted the weights. each neuron also has one bias: add the size of the next layer.")
        if got != want:
            return _hint(f"n_params({sizes}) should be {want}. between each pair of layers: a × b weights, plus b biases.")
    return _ok("33 numbers for the lab's network. big language models have billions, but each one is the same kind of number.")


# --- module 08 ---

def check_flatten(fn):
    import numpy as np
    for grid, want in (([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 4, 5, 6]), (np.arange(64).reshape(8, 8), list(range(64)))):
        got, err = _call(fn, grid)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("flatten gave back None. end it with return pixels.")
        a = np.asarray(got, dtype=object)
        if a.ndim != 1:
            return _hint("that's still a grid. add each value on its own, so you get one long list.")
        if len(a) == len(want) and list(a) == list(np.asarray(want).reshape(len(grid), -1).T.ravel()) and list(a) != list(want):
            return _hint("you've gone down the columns. go along each row first: the whole first row, then the second.")
        if list(a) != list(want):
            return _hint(f"flatten({np.asarray(grid).tolist()}) should start {list(want)[:6]}: every value, row by row.")
    return _ok("64 numbers in a row. to a model, that's all a picture is.")


def check_closest(fn):
    import numpy as np
    rng = np.random.default_rng(8)
    averages = rng.random((10, 64))
    for k in (3, 0, 9, 6):
        pixels = averages[k] + rng.normal(0, 0.05, 64)
        got, err = _call(fn, pixels, averages)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("closest_average gave back None. return the position of the smallest distance.")
        d = ((averages - pixels) ** 2).sum(axis=1)
        if got == int(np.argmax(d)) and got != k:
            return _hint("that's the farthest average. use np.argmin to find the smallest distance.")
        if isinstance(got, (float, np.floating)) and not float(got).is_integer():
            return _hint("that looks like a distance. return its position (np.argmin), which is the digit.")
        if got != k:
            return _hint(f"this image is closest to the average {k}, but you said {got}. distance = ((pixels - avg) ** 2).sum().")
    return _ok("closest average wins. no training loop at all, and it still reads most digits.")


def check_drawing(fn):
    rows = ["..##....", ".#..#...", "....#...", "...#....", "..#.....", ".####...", "........", "........"]
    drawing = "\n" + "\n".join(rows) + "\n"  # like a triple-quoted string
    want = [1 if c == "#" else 0 for c in "".join(rows)]
    got, err = _call(fn, drawing)
    if err:
        return _hint(f"your function crashed: {err}")
    if got is None:
        return _hint("drawing_to_pixels gave back None. end it with return pixels.")
    a = list(got)
    if len(a) == 8:
        return _hint("that's 8 rows. add every character to one list, so you get 64 numbers.")
    if len(a) != 64:
        return _hint(f"expected 64 numbers but got {len(a)}. loop over drawing.split(), which skips the line breaks.")
    if None in a:
        return _hint('some pixels are still None. append 1 for "#" and 0 for ".".')
    if a == [1 - v for v in want]:
        return _hint('it\'s inside out: "#" is ink, so it should be 1, and "." should be 0.')
    if a == [16 * v for v in want]:
        return _hint("the lab's pixels go from 0 to 1, not 0 to 16, so use 1 for ink.")
    if a != want:
        return _hint('every "#" should become 1 and every "." 0, row by row.')
    return _ok("your drawing is 64 numbers now, the same shape as every digit the network learned from.")


# --- module 09 ---

def check_shares(fn):
    counts = {"Adelie": 152, "Gentoo": 124, "Chinstrap": 68}
    total = sum(counts.values())
    got, err = _call(fn, counts)
    if err:
        return _hint(f"your function crashed: {err}")
    if not isinstance(got, dict):
        return _hint("shares should give back a dictionary, like {\"Adelie\": 0.44, ...}. end it with return result.")
    for name, n in counts.items():
        g = got.get(name)
        if g is None:
            return _hint(f"{name} has no share yet. give every name in counts a value.")
        if _close(g, 100 * n / total, 1e-3):
            return _hint("those are percentages. leave out the × 100, so the shares add up to 1.")
        if _close(g, n):
            return _hint(f"{name} is still its count, {n}. divide it by the total of all the counts.")
        if not _close(g, n / total, 1e-3):
            return _hint(f"{name} should be {n} / {total} = {n / total:.3f}. divide each count by the total, sum(counts.values()).")
    return _ok("adelie 0.44, gentoo 0.36, chinstrap 0.20. now you know who's in the data, and how much of it.")


def check_group_accuracy(fn):
    y_true = ["male", "female", "male", "female", "male", "female", "male"]
    y_pred = ["male", "female", "female", "male", "male", "male", "male"]
    groups = ["A", "A", "A", "B", "B", "B", "C"]
    want = {"A": 2 / 3, "B": 1 / 3, "C": 1.0}
    got, err = _call(fn, y_true, y_pred, groups)
    if err:
        return _hint(f"your function crashed: {err}")
    if not isinstance(got, dict):
        return _hint("group_accuracy should give back a dictionary: one accuracy per group. end it with return result.")
    if set(got) != set(want):
        return _hint(f"expected one entry per group, {sorted(want)}, but got {sorted(got)}.")
    if all(_close(got[g], 4 / 7) for g in want):
        return _hint("every group got the overall accuracy. only count the examples whose group is g.")
    if all(_close(got[g], v * groups.count(g)) for g, v in want.items()):
        return _hint("those are counts of right guesses. divide by how many examples are in the group.")
    for g, v in want.items():
        if not _close(got[g], v):
            return _hint(f"group {g} should be {v:.2f}: of its {groups.count(g)} examples, the share the model got right.")
    return _ok("one score per group. an overall score can hide a group the model fails.")


def check_worst_group(fn):
    for acc, want in (({"Adelie": 0.82, "Chinstrap": 0.85, "Gentoo": 0.47}, "Gentoo"), ({"x": 0.9, "y": 0.6, "z": 0.95}, "y")):
        got, err = _call(fn, acc)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("worst_group gave back None. end it with return.")
        if _close(got, min(acc.values())):
            return _hint("that's the lowest score. give back the group's name instead: the key, not the value.")
        if got == max(acc, key=acc.get):
            return _hint("that's the best group. you want the lowest accuracy: use min instead of max.")
        if got != want:
            return _hint(f"for {acc} the worst group is {want!r}. try min(acc, key=acc.get).")
    return _ok("always ask which group a model serves worst, not just how it does on average.")


CARD_FIELDS = ["name", "made_by", "when_and_where", "each_row", "who_is_missing", "good_for", "not_for"]


def check_card(card):
    if not isinstance(card, dict):
        return _hint("card should be the dictionary from the cell, with your answers in its quotes.")
    for field in CARD_FIELDS:
        if field not in card:
            return _hint(f"the card has lost its {field!r} line. copy it back from the cell above.")
        v = card[field]
        if not isinstance(v, str) or "..." in v or not v.strip():
            return _hint(f"{field!r} isn't filled in yet. replace the ... with your answer.")
        if field != "name" and len(v.split()) < 3:
            return _hint(f"{field!r} is very short. write a full phrase, so someone who's never seen the data understands it.")
    return _ok("every field is filled in. a dataset card like this is how real datasets tell people what they can and can't be trusted for.")


# --- module 10 ---

def check_pairs(fn):
    for name, want in (("emma", [(".", "e"), ("e", "m"), ("m", "m"), ("m", "a"), ("a", ".")]), ("al", [(".", "a"), ("a", "l"), ("l", ".")])):
        got, err = _call(fn, name)
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("pairs gave back None. end it with return result.")
        got = [tuple(p) if isinstance(p, (list, tuple)) else p for p in got]
        if None in got:
            return _hint("some pairs are still None. append (s[i], s[i + 1]): a letter and the one after it.")
        if got == want[1:-1] or got == want[:-1] or got == want[1:]:
            return _hint('the start or end pair is missing. the "." before and after the name count too: they mark where a name starts and stops.')
        if got != want:
            return _hint(f'pairs("{name}") should be {want}.')
    return _ok("every letter, paired with the one after it. that's all the model will learn from.")


def check_next_probs(fn):
    from collections import Counter
    for counts, want in ((Counter({"a": 3, "b": 1}), {"a": 0.75, "b": 0.25}), (Counter({"u": 6}), {"u": 1.0})):
        got, err = _call(fn, counts)
        if err:
            return _hint(f"your function crashed: {err}")
        if not isinstance(got, dict):
            return _hint("next_probs should give back a dictionary, like {\"a\": 0.75, \"b\": 0.25}. end it with return result.")
        if set(got) != set(want):
            return _hint(f"expected one entry per letter, {sorted(want)}, but got {sorted(got)}.")
        if all(_close(got[k], counts[k]) for k in want) and len(want) > 1:
            return _hint("those are still counts. divide each one by the total of all the counts.")
        for k, v in want.items():
            if not _close(got[k], v):
                return _hint(f"for {dict(counts)}, {k!r} should be {v}: its count divided by the total, {sum(counts.values())}.")
    return _ok("counts became probabilities, and they add up to 1.")


def check_make_name(fn):
    class _NeverStopped(Exception):
        pass

    def model(rules):
        calls = []

        def pick(letter):
            calls.append(letter)
            if len(calls) > 50:  # a loop that ignores "." would run forever
                raise _NeverStopped()
            return rules[letter]
        return pick

    for rules, want in (({".": "a", "a": "b", "b": "."}, "ab"), ({".": "."}, "")):
        got, err = _call(fn, model(rules))
        if err and err.startswith("_NeverStopped"):
            return _hint('your loop never stopped. when the picked letter is ".", return name.')
        if err:
            return _hint(f"your function crashed: {err}")
        if got is None:
            return _hint("make_name gave back None. add each letter to the end of name: name = name + letter.")
        if isinstance(got, str) and "." in got:
            return _hint('the "." got into the name. it means "stop", so return the name as soon as you pick one.')
        if got != want:
            return _hint(f"with a model that always picks a, then b, then stop, the name should be {want!r}, but yours gave {got!r}.")
    return _ok("pick a letter, add it, repeat until stop. a chatbot writes with exactly this loop, just with word pieces.")


# --- final project: these only confirm results exist and add up. they can't judge how good the thinking is ---

PLAN_FIELDS = ["client", "question", "prediction", "rule"]
PROJECT_CARD_FIELDS = ["name", "trained_on", "works_worst_for", "verdict", "why"]
VERDICTS = ["use it", "don't use it", "use it only for some groups"]


def _filled(d, fields, what, exempt=()):
    # ret a hint msg for the first empty/missing field, else None
    if not isinstance(d, dict):
        return f"{what} should be the dictionary from the cell, with your answers in its quotes."
    for field in fields:
        if field not in d:
            return f"{what} has lost its {field!r} line. copy it back from the cell above."
        v = d[field]
        if not isinstance(v, str) or "..." in v or not v.strip():
            return f"{field!r} isn't filled in yet. replace the ... with your answer."
        if field not in exempt and len(v.split()) < 3:
            return f"{field!r} is very short. write a full phrase, so someone who's never seen your notebook understands it."
    return None


def check_plan(plan):
    if msg := _filled(plan, PLAN_FIELDS, "plan"):
        return _hint(msg)
    m = plan.get("min_score")
    if isinstance(m, bool) or not isinstance(m, (int, float)) or not 0 < m <= 1:
        return _hint("min_score should be a number between 0 and 1, like 0.85: the lowest score you'd accept for every group.")
    return _ok(f"your rule is written down before you've seen a single score: every group needs at least {m}. no moving the goalposts later.")


def check_tried(tried, chosen):
    if not isinstance(tried, dict):
        return _hint("tried should be a dictionary: a short description of each model, and its validation score.")
    for k, v in tried.items():
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 1:
            return _hint(f"the score for {k!r} should be a number from 0 to 1. use score_on_validation(...) to get it.")
    if len(tried) < 3:
        return _hint(f"you've tried {len(tried)} so far. try at least 3 different models or settings, so your choice is a real choice.")
    if chosen not in tried:
        return _hint("chosen should be one of the descriptions in tried, copied exactly, quotes and all.")
    best = max(tried, key=tried.get)
    note = "" if chosen == best else f" it isn't the best on validation ({best!r} is), so say why in your card."
    return _ok(f"{len(tried)} tried, all scored on validation, none on the test set.{note}")


def check_test(test_looks):
    if not isinstance(test_looks, int) or test_looks < 1:
        return _hint("run the test cell above first. it counts its own runs in test_looks.")
    if test_looks == 1:
        return _ok("one look at the test set. that's an honest test.")
    return _ok(f"you looked at the test set {test_looks} times. that's fine to admit: put it in your card, because each extra look makes the score a little less trustworthy.")


def check_verdict(card, group_scores, plan):
    if msg := _filled(card, PROJECT_CARD_FIELDS, "card", exempt=("name", "verdict")):
        return _hint(msg)
    verdict = card["verdict"].strip().lower().replace("’", "'")
    if verdict not in VERDICTS:
        return _hint(f"verdict should be one of: {', '.join(repr(v) for v in VERDICTS)}.")
    if not isinstance(group_scores, dict) or not group_scores:
        return _hint("group_scores is empty. run the group cell above first.")
    m = plan.get("min_score", 0) if isinstance(plan, dict) else 0
    passed = [g for g, s in group_scores.items() if s >= m]
    if verdict == "use it" and len(passed) < len(group_scores):
        failed = ", ".join(str(g) for g in group_scores if g not in passed)
        return _hint(f"your rule needs at least {m} for every group, and {failed} is below it. you set the rule before testing so it can't bend: change the verdict, and say in 'why' what would fix the model.")
    if verdict == "use it only for some groups" and not passed:
        return _hint(f"no group reaches your rule of {m}, so there's no group to use it for.")
    return _ok("your verdict follows from your own rule and your test. that's a decision backed by evidence.")


# --- completion codes: proof a lab was really done. same scheme as book/_static/progress.js (bpCodeOk) ---
# shortcut: the scheme is public, so a determined learner can forge a code; it stops casual box-ticking only

MODULE_CHECKS = {
    "00": ["check_average", "check_double", "check_count_vowels", "check_fahrenheit", "check_describe", "check_biggest", "check_mean_of"],
    "01": ["check_clean", "check_mean_mass", "check_filter", "check_ratio", "check_longest_flipper"],
    "02": ["check_split", "check_accuracy", "check_wrong", "check_knn", "check_scaled"],
    "03": ["check_mse", "check_trained", "check_numeric_grad", "check_prediction"],
    "04": ["check_sigmoid", "check_decide", "check_score", "check_log_loss"],
    "05": ["check_poly_error", "check_best_degree", "check_precision_recall"],
    "06": ["check_my_rule", "check_gini", "check_split_score", "check_vote"],
    "07": ["check_relu", "check_neuron", "check_band_net", "check_n_params"],
    "08": ["check_flatten", "check_closest", "check_drawing"],
    "09": ["check_shares", "check_group_accuracy", "check_worst_group", "check_card"],
    "10": ["check_pairs", "check_next_probs", "check_make_name"],
    "project": ["check_plan", "check_tried", "check_test", "check_verdict"],
}
_ALPHA = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # no I or O: easy to copy by hand


def _fnv(text):
    h = 0x811C9DC5
    for b in text.encode():
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h


def _code(tag, rand):
    h = _fnv(f"blueprnt|{tag}|{rand}")
    return f"BP-{tag}-{rand}-{_ALPHA[h % 32]}{_ALPHA[(h >> 5) % 32]}"


def _valid_code(code):
    parts = str(code).strip().upper().split("-")
    return len(parts) == 4 and parts[0] == "BP" and len(parts[2]) == 4 and _code(parts[1], parts[2]) == "-".join(parts)


def completion_code(module):
    import secrets
    mid = str(module).lower()
    mid = mid.zfill(2) if mid.isdigit() else mid
    if mid not in MODULE_CHECKS:
        return _hint(f"there's no module {module!r}. use the number, like completion_code(\"03\"), or completion_code(\"project\").")
    missing = [n for n in MODULE_CHECKS[mid] if n not in _passed]
    if missing:
        names = ", ".join(n.replace("check_", "") for n in missing)
        return _hint(f"{len(missing)} of {len(MODULE_CHECKS[mid])} checks haven't passed yet: {names}. finish those tasks and run their checks. "
                     "reopened the notebook? python forgot your results: choose run > run all cells, then run this cell again.")
    tag = "PR" if mid == "project" else mid
    code = _code(tag, "".join(secrets.choice(_ALPHA) for _ in range(4)))
    what = "the final project" if mid == "project" else f"module {mid}"
    print(f"🎓 every check passed. your completion code for {what}: {code}")
    print("copy it into the hand-in checklist on the lesson page. it holds no personal information.")


def _track(fn):
    # remember which check is running, so _ok can record that it passed
    import functools

    @functools.wraps(fn)
    def run(*args, **kwargs):
        _passed.discard(fn.__name__)
        _current[0] = fn.__name__
        try:
            return fn(*args, **kwargs)
        finally:
            _current[0] = None
    return run


for _name in __all__:
    if _name.startswith("check_"):
        globals()[_name] = _track(globals()[_name])
assert {n for v in MODULE_CHECKS.values() for n in v} <= set(__all__), "MODULE_CHECKS names a check that doesn't exist"
