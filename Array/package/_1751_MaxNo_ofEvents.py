events = [[1,2,4],[3,4,3],[2,3,10]]
k = 2
def maxValue(events, k):

    events.sort()
    count = 0
    prev_event = events[0]
    max_rewards = prev_event[-1]
    for i in range(1, len(events)):
        if count > k:
            break
        current_event = events[i]
        print("old : ",prev_event, " new : ", current_event[-1])
        if prev_event[1] < current_event[0]:
            count += 1
            max_rewards += current_event[-1]
            prev_event = events[i]
        else:
            if events[i][-1] > max_rewards:
                max_rewards = events[i][-1]
    print(max_rewards)
maxValue(events, k)