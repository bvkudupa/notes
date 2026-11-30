# Forward Deployed Engineering (FDE)

This chapter introduces the Forward Deployed Engineer: an engineer who works
with a customer to find a useful problem, build and measure a solution using
the customer's data and systems, and help the solution survive after handover.
Lesson 1 introduces the role, its responsibilities, and how it differs from
an ML engineer and a solutions architect. The engagement lifecycle will be
added as lesson 2 when its notes are ready.

## Learning path

| Step | Lesson | Materials |
| --- | --- | --- |
| 1 | [What an FDE Does](#1-what-an-fde-does) | [Responsibilities](./01-What-an-FDE-Does/screenshots/fde-responsibilities.png), [typical day](./01-What-an-FDE-Does/screenshots/typical-fde-day.png), [role quiz](./01-What-an-FDE-Does/screenshots/fde-role-quiz.png), [role boundaries](./01-What-an-FDE-Does/screenshots/role-boundaries.png), [model-quality quiz](./01-What-an-FDE-Does/screenshots/model-quality-ownership-quiz.png) |

## 1. What an FDE Does

An FDE works directly with a customer to choose a useful AI problem and deliver
a working solution. The work is not just calling a model: it includes
understanding the customer's needs and systems, preparing data, measuring
quality, and helping the customer's team operate the solution.

![Four responsibilities of an FDE, from finding the right problem through making the solution survive](./01-What-an-FDE-Does/screenshots/fde-responsibilities.png)

### Four primary responsibilities

1. **Find the right problem.** Work with the customer to choose a use case where
   AI can help. Saying no to a poor fit is part of the job.
2. **Build fast.** Connect the model to the customer's documents and APIs, then
   get a working version in front of real users in days rather than months.
3. **Prove it works.** Build tests that measure how often answers are right
   and share the results with the customer. “It looks good” is not proof.
4. **Make it survive.** Add cost limits, safety rules, and logging, then teach
   the customer's team to run the solution after handover.

### A typical FDE day

The workday may include cleaning data, collecting examples of failures,
measuring quality, unblocking people, and teaching the solution's owner.
Writing prompts or calling the model can take only a small part of the day;
data, measurement, and working with people take much of the effort.

These activities connect to the four responsibilities: cleaning data helps
build the solution, a test set helps prove it works, and helping Priya or
another owner operate it helps make it survive.

![A typical FDE day: clean data, collect failures, measure quality, unblock people, and teach the owner](./01-What-an-FDE-Does/screenshots/typical-fde-day.png)

### Quick check: recognize the FDE role

In the hospital scenario, an engineer interviews the records team, chooses a
use case, builds a discharge-summary assistant on hospital data, measures its
accuracy, and trains hospital staff. This describes an FDE because the engineer
owns the path from problem selection to a working, measured, handed-over
solution.

![Quiz identifying the FDE role from a hospital project scenario](./01-What-an-FDE-Does/screenshots/fde-role-quiz.png)

### FDE vs. Solutions Architect vs. ML Engineer

These roles can appear together on a customer engagement, but they focus on
different parts of the work:

| Role | Main focus |
| --- | --- |
| Solutions architect | Advises on the solution's overall shape: reviews systems and recommends where the model and integrations should fit. |
| ML engineer | Builds or improves the model itself, such as training or tuning it for use across customers. |
| FDE | Ships a solution for a particular customer by connecting the model to that customer's data and systems, testing it, and working with the people who will use it. |

For example, the architect may recommend how to connect a bank's systems; the
ML engineer builds the underlying model; and the FDE implements and tests the
bank's solution. A useful way to distinguish the roles is to ask: who advises
on the design, who builds the model, and who ships the customer solution?

At a small vendor, one person may wear more than one hat. The distinction is
still useful: identify whether the work is primarily advising, building the
model, or shipping the customer-specific solution.

In this example, the FDE writes and deploys the customer-side solution, the
ML engineer handles the model's training, and the architect recommends the
overall shape.

![Comparison of the solutions architect, ML engineer, and FDE across vendor and customer work](./01-What-an-FDE-Does/screenshots/role-boundaries.png)

### Who owns a model-quality problem?

Suppose a claims assistant works generally but often gives incorrect answers
about one rare policy type, even when given good context. First improve what
the FDE controls, such as retrieval and instructions for that policy type.
Then give the ML team concrete failing examples of any remaining weakness in
the model. This separates solution-layer improvements from model-layer work
without abandoning the customer or trying to retrain the model alone.

![Quiz about responding to a model-quality problem for a rare insurance policy type](./01-What-an-FDE-Does/screenshots/model-quality-ownership-quiz.png)
