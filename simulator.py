import numpy as np
from task import Task
from Event import Event
from fes import FES
from expert import Expert
from expert_pool import ExpertPool
from system_model import SystemModel


def run_simulation(params, rng):
    T = params.run_length

    sojourn_times = []
    system_model = SystemModel(params.a, params.delta)

    task_pool = []

    fes = FES()  # event queue
    time = np.random.exponential(1 / params.lam)
    e = Event(time, Event.ARRIVAL, "task")
    fes.add(e)

    t = time

    policy = params.algorithm

    expert_configuration = params.expert_configuration
    expert_pool = ExpertPool()
    for i, expert_type in enumerate(expert_configuration):
        expert_pool.addExpert(Expert(i + 1, expert_type))

    def matching_attempt(current_time):
        idle_experts = expert_pool.idleExperts()
        if idle_experts and task_pool:
            expert, matched_task = policy.match(idle_experts, task_pool)
            task_pool.remove(matched_task)
            expert.startTask(matched_task)
            service_time = np.random.exponential(1)
            completion = Event(
                current_time + service_time, Event.COMPLETION, matched_task, expert
            )
            fes.add(completion)

    while t < T:
        e = fes.next()
        t = e.time
        print("Event at time ", t)
        if e.eventType == Event.ARRIVAL:
            # handle arrival logic
            print("event arrived")
            true_type = rng.choice([1, 2])
            task = Task(true_type, t)
            task_pool.append(task)
            matching_attempt(t)
            new_time = np.random.exponential(1 / params.lam)
            next_e = Event(new_time + t, Event.ARRIVAL, "task")
            fes.add(next_e)
        elif e.eventType == Event.COMPLETION:
            # handle completion logic
            expert = e.server
            task = e.task
            p = system_model.p_success(expert.type, task.true_type)
            success = rng.random() < p
            if success:
                task.departure_time = t
                if t > params.warm_up:
                    sojourn_times.append((t, task.departure_time - task.arrival_time))
            else:
                task.update_belief(expert.type, system_model)
                task_pool.append(task)
            expert.completeTask()
            matching_attempt(t)
    return sojourn_times
