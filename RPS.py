state = {}

def player(prev_play, opponent_history=[]):
    if prev_play == "":
        opponent_history.clear()
        state.clear()
        state['transitions'] = {}
        state['n_gram'] = 5

    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    
    n = state['n_gram']
    if len(opponent_history) > n:
        sequence = "".join(opponent_history[-n:])
        outcome = prev_play

        if sequence not in state['transitions']:
            state['transitions'][sequence] = {'R': 0, 'P': 0, 'S': 0}
        
        state['transitions'][sequence][outcome] += 1

    if len(opponent_history) >= n - 1:
        key = "".join(opponent_history[-(n - 1):]) + prev_play
        
        if key in state['transitions'] and sum(state['transitions'][key].values()) > 0:
            outcomes = state['transitions'][key]
            prediction = max(outcomes, key=outcomes.get)
            my_move = ideal_response[prediction]
        else:
            my_move = ideal_response.get(prev_play, 'P')
    else:
        my_move = ideal_response.get(prev_play, 'P')

    opponent_history.append(prev_play)
    
    return my_move