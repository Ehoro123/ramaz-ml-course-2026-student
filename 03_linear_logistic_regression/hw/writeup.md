# HW03 Writeup — Linear and Logistic Regression

Run `uv run python analysis.py` to generate your results, then answer the
questions below. Replace each `[your answer here]` with your actual response.

---

## Question 1 (3 pts): Learning Rate Effects

**Run `analysis.py`. It trains your linear regression model with three learning
rates: `lr=2e-5`, `lr=0.02`, and `lr=1.0`. Look at the `loss_curve.png` plot
and the printed loss values.**

**a)** Describe what the loss curve looks like for each learning rate.
What happens to the loss over the 200 epochs in each case?

For lr=2e-05, the curve appears almost flat. The loss only goes from 2.81 to 2.79 over the full 200 epochs, so it barely reduces the loss at all.
For lr=1, at first the loss/curve immediately dips straight down, and then overshoots as the epochs go on to 200 epochs increasing the loss more and more.
For lr=0.02, the curve consistently reduces in loss until as it nears 200 epochs it begins to plateau.

**b)** Which learning rate worked best within these 200 epochs? Describe what
the other runs suggest about steps that are too small or too large. Use
specific numbers from your printed output to support your answer.

lr=0.02 worked best. It smoothly reduced the loss to 0.298 and kept stable, with a test loss of 0.3037.
lr=2e-05 goes to show that too small of a learning rate will reduce the loss far too slowly (only 2.81 → 2.79 in 200 epochs), causing a much more expensive training to achieve a decent model.
lr=1 shows us that too big of a learning rate can at first possibly reduce the loss very quickly (it reached 0.264, even lower than 0.02's 0.298), but with the risk of it overshooting very quickly and dangerously, in this case ending at 19.8.

---

## Question 2 (3 pts): The Decision Boundary

**Look at your `decision_boundary.png` and the printed learned parameters
`w = [w1, w2]` and `b`.**

**a)** The decision boundary is the line where $\hat{y} = 0.5$, which means
$\sigma(x_1 w_1 + x_2 w_2 + b) = 0.5$.
Since $\sigma(z) = 0.5$ exactly when $z = 0$, the boundary satisfies:

$$x_1 w_1 + x_2 w_2 + b = 0$$

Using your actual trained values of $w_1$, $w_2$, and $b$, rewrite this as a
line equation in the form $x_2 = m x_1 + c$.
What are $m$ and $c$ in terms of $w_1$, $w_2$, and $b$?
If $w_2 = 0$, describe the boundary directly from the equation instead.

Solving w1·x1 + w2·x2 + b = 0 for x2 gives x2 = (−w1/w2)·x1 + (−b/w2), so m = −w1/w2 and c = −b/w2.
Plugging in my values (w1 = 4.4866, w2 = −3.2822, b = 0.7950):
m = −4.4866/−3.2822 ≈ 1.367 and c = −0.7950/−3.2822 ≈ 0.242
So in the end the boundary line is x2 = 1.367·x1 + 0.242.

**b)** The plot shows the test points. How many of those points did the model
misclassify? Use the plot and the test accuracy to explain what you can conclude
about how well the model generalized to held-out examples.

The model didn't misclassify any of the 20 test points (100% test accuracy). Given the model has never seen these points during it's training, it shows that it generalized well to new flowers. Though the test set was pretty small (only 20 points), and these 2 species are easy to differentiate, so it's not too surprising.

---

## Question 3 (4 pts): One Gradient, Two Models

**Your base class `LinearModel` has a single `gradient` method, yet it correctly
trains both `LinearRegression` and `LogisticRegression`. That works because both
gradients reduce to the exact same formula:**

$$\frac{\partial L}{\partial \mathbf{w}} = \frac{1}{n} X^\top (\hat{\mathbf{y}} - \mathbf{y})$$

**a)** Linear regression uses `MSE = (1/2n) sum (yhat_i - y_i)^2`. Differentiate
the squared error term $(\hat{y}_i - y_i)^2$ with respect to $w_j$ and show how
the factor of 2 from the power rule cancels the $1/2$ in front, leaving the
formula above. Where would an extra factor of 2 appear if you had **not**
included the $1/2$?

d/dw_j (y hat_i - y_i)^2 = 2(y hat_i - y_i) * x_ij

(1/(2n)) * sum_i 2(y hat_i - y_i) * x_ij = (1/n) * sum_i (y hat_i - y_i) * x_ij = (1/n) * X^T (y hat - y)

Without the 1/2, the extra 2 would appear in front of the formula, turning the 1/n into 2/n:
$$\frac{\partial L}{\partial \mathbf{w}} = \frac{2}{n} X^\top (\hat{\mathbf{y}} - \mathbf{y})$$

**b)** Logistic regression uses binary cross-entropy with no $1/2$ factor, yet
its gradient is the *same* formula. Work through the BCE gradient yourself and explain in one or two sentences what
cancels in the BCE case so that no factor of 2 (and no leftover $\sigma'(z)$
term) survives.

The BCE derivative with respect to y hat is (y hat − y)/(y hat(1 − y hat)), and the sigmoid's derivative is σ'(z) = y hat(1 − y hat), so when you multiply them in the chain rule, the y hat(1 − y hat) cancels and leaves just (y hat − y)·xj. There's no square in BCE, so no factor of 2 appears either.

---

## Question 4 (3 pts): The Number You Have To Beat

**Before it trains the Iris model, `analysis.py` finds the most common class
in the training labels. The baseline always predicts that class and evaluates
those predictions on the test split.**

**a)** Report the baseline and model accuracies on the **test** split.
What is their difference in percentage points, and which scored higher?

From the test split, the Baseline was 40% accurate, and the Model was 100% accurate. Which is a difference of 60 percentage points, with the model scoring higher.

**b)** Why is a constant prediction a meaningful comparison? Consider another
dataset where class 0 is the training majority and accounts for 95 of the 100
test labels. If a model reported 94% test accuracy, what would you conclude
from comparing it with the baseline?

A constant prediction is meaningful because it goes to show what accuracy you'd get without using any of the features at all, so it's the number a model has to beat to actually be useful. In the example, the dumb baseline model already got 95%, so a model with 94% test accuracy is actually worse than just using the dumb model. Even though 94% sounds high, it shows that the model didn't learn anything useful.
