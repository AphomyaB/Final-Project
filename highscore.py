
def load_high_score():
    scores = []
    try:
        f = open("highscore.txt", "r")
        for line in f:
            scores.append(int(line))
        f.close()
        value = int(f.read())
    except (FileNotFoundError, ValueError):
        pass
    return scores
    
    
def add_scores(score, scores):
    scores.append(score)
    scores.sort(reverse=True)
    scores = scores[:5]
    f = open ("highscores.txt", "w")
    for s in scores:
        f.write(str(s) + "\n")
    f.close()
    return scores

