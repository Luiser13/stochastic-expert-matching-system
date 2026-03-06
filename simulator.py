import numpy as np
from task import Task
from event import Event
from fes import FES
from expert import Expert
from expert_pool import ExpertPool
from system_model import SystemModel


def run_simulation(params, rng):
    T = params.sim_length

    # We collect (departure_time, sojourn_time) tuples so callers can filter by time if needed
    sojourn_times = []
    system_model = SystemModel(params.a, params.delta)

    # Shared task pool - tasks waiting to be matched to an expert
    task_pool = []

    # Schedule the first arrival and seed the simulation clock
    fes = FES()  # event queue
    time = rng.exponential(1 / params.lambda_val)
    e = Event(time, Event.ARRIVAL, None)
    fes.add(e)

    t = time

    policy = params.algorithm

    # Build the expert pool from the configuration list (e.g. [1, 2] for one of each type)
    expert_configuration = params.expert_configuration
    expert_pool = ExpertPool()
    for i, expert_type in enumerate(expert_configuration):
        expert_pool.addExpert(Expert(i + 1, expert_type))

    # Try to match an idle expert to a waiting task - called after every arrival and completion
    def matching_attempt(current_time):
        idle_experts = expert_pool.idleExperts()
        if idle_experts and task_pool:
            expert, matched_task = policy.match(idle_experts, task_pool)
            task_pool.remove(matched_task)
            expert.startTask(matched_task)
            # Service time is Exp(1), independent of task/expert types
            service_time = rng.exponential(1)
            completion = Event(
                current_time + service_time, Event.COMPLETION, matched_task, expert
            )
            fes.add(completion)

    # Main simulation loop
    while not fes.isEmpty():
        e = fes.next()
        t = e.time
        # Stop processing events past the sim horizon
        if t >= T:
            break
        if e.eventType == Event.ARRIVAL:
            # Draw true type uniformly, add to pool, try to match immediately
            true_type = rng.choice([1, 2])
            task = Task(true_type, t)
            task_pool.append(task)
            matching_attempt(t)
            # Schedule the next arrival
            new_time = rng.exponential(1 / params.lambda_val)
            next_e = Event(new_time + t, Event.ARRIVAL, None)
            fes.add(next_e)
        elif e.eventType == Event.COMPLETION:
            expert = e.server
            task = e.task
            # Draw success based on the true task type (hidden from the policy)
            p = system_model.p_success(expert.type, task.true_type)
            success = rng.random() < p
            if success:
                # Task leaves the system - record sojourn if past warmup
                task.departure_time = t
                if task.arrival_time >= params.warmup_period:
                    sojourn_times.append((t, task.sojourn_time()))
            else:
                # Failed attempt - update belief and requeue the task
                task.update_belief(expert.type, system_model)
                task_pool.append(task)
            expert.completeTask()
            matching_attempt(t)
    return sojourn_times
