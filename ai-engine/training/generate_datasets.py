import pandas as pd
import numpy as np

np.random.seed(42)

# Synthetic Q&A dataset
qs = [
    {'mode':'Technical','question':'Explain polymorphism in OOP.'},
    {'mode':'Coding','question':'Describe logic to reverse a linked list.'},
    {'mode':'Aptitude','question':'Probability of two heads in two tosses?'},
    {'mode':'HR','question':'Tell me about a challenge you overcame.'},
    {'mode':'Reverse','question':'Ask the interviewer about product strategy.'},
    {'mode':'Cultural','question':'Handling diverse team perspectives?'}
]
questions_df = pd.DataFrame(qs)
questions_df.to_csv('datasets/questions.csv', index=False)

answers = []
for q in qs:
    for i in range(100):
        clarity = np.clip(np.random.normal(0.7, 0.15), 0, 1)
        grammar = np.clip(np.random.normal(0.7, 0.15), 0, 1)
        relevance = np.clip(np.random.normal(0.7, 0.2), 0, 1)
        similarity = np.clip(np.random.normal(0.6, 0.2), 0, 1)
        overall = np.clip((clarity+grammar+relevance+similarity)/4, 0, 1)
        answers.append({ 'mode': q['mode'], 'clarity': clarity, 'grammar': grammar, 'relevance': relevance, 'similarity': similarity, 'overall': overall })

answers_df = pd.DataFrame(answers)
answers_df.to_csv('datasets/answers.csv', index=False)

# Emotion synthetic features
emotions = []
for i in range(300):
    label = np.random.choice(['Neutral','Confident','Nervous'])
    pitch = np.random.uniform(100, 220)
    energy = np.random.uniform(0.001, 0.02)
    rate = np.random.uniform(0.02, 0.2)
    pause = np.random.uniform(0.1, 1.0)
    mfcc = np.random.uniform(-100, 100)
    emotions.append({ 'pitch':pitch,'energy':energy,'rate':rate,'pause':pause,'mfcc':mfcc,'label':label })

emotions_df = pd.DataFrame(emotions)
emotions_df.to_csv('datasets/emotions.csv', index=False)

print('Synthetic datasets generated.')
