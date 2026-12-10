"""Student scores analysis: load scores from a text file (one per line)
and report count, average, maximum and curved scores."""

import sys


class Score:
    def __init__(self, file_name):
        self.scores = self.load_scores(file_name)

    def load_scores(self, file_name):
        with open(file_name, 'r') as file:
            return [int(line.strip()) for line in file if line.strip()]

    def get_shape(self):
        return len(self.scores)

    def get_average(self):
        return sum(self.scores) / len(self.scores)

    def get_max(self):
        return max(self.scores)

    def get_curved(self, max_score):
        # Shift every score up by (100 - max) so the top score becomes 100
        return [100 - (max_score - score) for score in self.scores]


if __name__ == "__main__":
    file_name = sys.argv[1] if len(sys.argv) > 1 else 'sample_scores.txt'
    score = Score(file_name)
    print(f'shape = {score.get_shape()}')
    print(f'Average score = {score.get_average():.2f}')
    max_score = score.get_max()
    print(f'Max score = {max_score}')
    print(f'Curved scores {score.get_curved(max_score)}')
