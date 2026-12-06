# Glossary

Every term the lessons use, explained in plain words. Whenever a lesson links a word, it links here.

```{glossary}
accuracy
  The fraction of a model's guesses that are right. 0.9 means 9 out of 10 correct.

activation function
  The last step inside a neuron: a simple function applied to its total, such as ReLU or the sigmoid. Without it, stacking neurons could only ever draw straight lines.

array
  A list of numbers stored by numpy so that maths on all of them at once is fast.

average
  The total of some numbers divided by how many numbers there are. Also called the **mean**.

backpropagation
  How a neural network works out which way to nudge every weight, layer by layer from the output back to the inputs, so gradient descent can make the loss smaller.

bar chart
  A chart that compares counts or amounts using bars of different lengths.

baseline
  The score of a simple, lazy strategy, such as always guessing the most common answer. A useful model must beat it.

bootstrap sample
  A copy of a dataset made by picking examples at random, as many as there are, with repeats allowed. Some examples appear twice and some not at all. Each tree in a random forest learns from its own bootstrap sample.

cell
  A box in a notebook that holds code or text. Run a code cell with Shift + Enter.

classifier
  A model that sorts examples into groups, like guessing whether a penguin is Adelie or Chinstrap.

column
  One kind of measurement in a table, such as "bill length". Every row has a value for it (or a gap).

context
  The text a language model looks at when it predicts what comes next. Ours remembers 1 to 5 letters; a chatbot remembers thousands of tokens.

data
  Recorded facts, such as measurements of penguins. Machine learning learns patterns from data.

data augmentation
  Making extra training examples by changing the ones you have, for example moving, turning or brightening images, so a model learns that those changes don't alter the answer.

DataFrame
  A table of data in pandas, with named columns and one row per example.

dataset card
  A short description that travels with a dataset: who made it, when and where, what each row is, who is missing, and what it should and shouldn't be used for.

decision boundary
  The line (or curve) where a classifier's guess switches from one group to another.

decision tree
  A model that asks a series of yes/no questions about an example, like a flowchart, until it reaches an answer. You can read it and follow how it decided.

error
  Python's message that something went wrong, with the kind of problem and the line where it happened. Also called an **exception**.

false negative
  A real positive the model missed: it said no, but the answer was yes.

false positive
  A false alarm: the model said yes, but the answer was no.

feature
  A measurement the model uses to make a guess, such as flipper length. Features are usually called `X`.

feature importance
  How much each measurement helped a model such as a random forest, added up over all its splits. The importances add up to 1.

fit
  The learning step: the model looks at the training data and adjusts itself. In scikit-learn: `model.fit(X_train, y_train)`.

flattening
  Laying the rows of an image end to end so the whole grid becomes one row of numbers. An 8 by 8 image becomes 64 numbers.

function
  A named, reusable recipe of code. You give it inputs, and it can `return` a result.

Gini impurity
  A number for how mixed a group is. 0 means every example is the same kind; bigger means more mixed. A decision tree picks the split that leaves its groups least mixed.

gradient
  How steeply the loss changes when you nudge a number in the model, and in which direction. Stepping against the gradient lowers the loss.

gradient descent
  Training by repeated small steps downhill: work out the gradient, step the other way, repeat.

group accuracy
  A model's accuracy measured separately for one group, such as one species or one group of people. It can reveal a group that the overall accuracy hides.

hidden layer
  A layer of neurons between a network's inputs and its output. Each neuron in it makes its own cut, and the next layer combines them.

histogram
  A chart that shows how often values fall into each range, so you can see the shape of the data.

index
  An item's position in a list. Python counts from 0, so index 0 is the first item.

intercept
  Where a line crosses x = 0; the `b` in y = w × x + b.

k-nearest neighbours
  A model that guesses by finding the *k* training examples most similar to the new one and taking the most common answer among them. Short form: kNN.

kernel
  The running Python behind a notebook. Restarting the kernel wipes all variables, so you run the cells again from the top.

label
  The answer the model learns to guess, such as a penguin's species. Labels are usually called `y`.

language model
  A model that learns, from training text, what tends to come next, and writes by predicting, picking and adding one piece at a time.

leaf
  An end point of a decision tree, where it stops asking questions and gives its answer.

learning rate
  How big each gradient-descent step is. Too small learns slowly; too big overshoots and can blow up.

list
  Many values stored in order, inside square brackets: `[18, 21, 19]`.

local minimum
  A dip in the loss that isn't the lowest one. Gradient descent only walks downhill, so it can get stuck in one.

logistic regression
  A classifier that gives each example a score from a straight-line formula, then turns it into a probability with the sigmoid.

loop
  Code that repeats, for example once for every item in a list (`for t in temps:`).

loss
  One number for how wrong a model is on some data. Training tries to make it as small as possible.

machine learning
  Getting a computer to learn a pattern from examples, instead of a person writing every rule by hand.

mean squared error
  A loss: square each difference between the true value and the guess, then take the mean.

median
  The middle value when numbers are sorted. Less affected by a few extreme values than the average.

missing value
  An empty cell in a table, where nothing was recorded. Shown as `nan` ("not a number").

model
  A program that learns a pattern from examples and uses it to make guesses about new examples.

neural network
  A model made of layers of neurons, where each layer's outputs are the next layer's inputs. It learns its weights by gradient descent.

neuron
  The basic part of a neural network. It multiplies its inputs by weights, adds a bias, and puts the total through an activation function.

noise
  Random wobble in data that no rule can predict.

notebook
  A document that mixes text and code cells you can run. The labs in this course are notebooks.

numpy
  The Python library for fast maths on lots of numbers at once.

overfitting
  When a model learns its training examples so closely, noise and all, that it does worse on new examples. A perfect training score can be a sign of it.

pandas
  The Python library for working with tables of data (DataFrames).

pixel
  One tiny square of a digital image. Each pixel is stored as a number for how dark or bright it is (or three numbers, for red, green and blue).

precision
  Of the times a model says yes, the fraction that are right: tp / (tp + fp).

predict
  Ask a trained model for its guesses about examples. In scikit-learn: `model.predict(X_test)`.

probability
  How likely something is, from 0 (impossible) to 1 (certain). 0.5 means a coin flip.

random forest
  Many decision trees, each grown on a different bootstrap sample, that vote on the answer. Usually steadier and more accurate than one tree.

random seed
  A number that fixes what "random" choices come out, so results are the same every run. In scikit-learn it is called `random_state`.

recall
  Of the real yeses, the fraction the model found: tp / (tp + fn).

ReLU
  Short for rectified linear unit, the most common activation function: relu(z) = max(0, z). Negative numbers become 0; positive numbers pass through.

return
  The word that makes a function hand back a value to whoever called it.

row
  One example in a table, such as one penguin.

sampling bias
  When the data doesn't represent the people or things a model will be used on, for example because a group was left out when the data was collected.

scatter plot
  A chart with one dot per example, placed by two measurements, so you can see how they relate.

scikit-learn
  A popular Python library of ready-made machine-learning models and tools.

sigmoid
  A function that squashes any number into the range 0 to 1: `1 / (1 + np.exp(-z))`. It turns a score into a probability.

slope
  How steep a line is: how much y goes up when x goes up by 1. The `w` in y = w × x + b.

split
  One yes/no question in a decision tree, such as "is the flipper longer than 206 mm?". It divides the examples into two groups.

temperature
  A setting that changes how a language model picks. Low temperature sticks to the most likely choices; high temperature gives unlikely ones more of a chance.

test set
  Examples kept aside and never shown to the model while it learns. Used to check how well it does on new data.

token
  One piece of text a language model works with: a letter in our model, or a word or part of a word in a chatbot.

train/test split
  Dividing the data into a training set and a test set, usually at random.

training set
  The examples a model learns from.

true positive
  A correct yes: the model said yes, and the answer was yes.

underfitting
  When a model is too simple to follow the real pattern in the data, so it does badly even on its training examples.

validation set
  Examples kept aside from training and used to compare and choose between models. The test set is then saved for one final, honest score.

variable
  A name that stores a value, like a labelled box: `temperature = 21`.
```
