import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
import xgboost as xgb
import joblib

# Train emotion classifier
emo = pd.read_csv('datasets/emotions.csv')
X_emo = emo[['pitch','energy','rate','pause','mfcc']].values
label_map = {'Neutral':0,'Confident':1,'Nervous':2}
y_emo = emo['label'].map(label_map).values
rf_emo = RandomForestClassifier(n_estimators=200, random_state=42)
rf_emo.fit(X_emo, y_emo)
joblib.dump(rf_emo, 'models/emotion_rf.joblib')

# Train decision models from answers
ans = pd.read_csv('datasets/answers.csv')
X_ans = ans[['relevance','similarity','grammar','clarity']].values
# Add synthetic emotion confidence and rate features
emo_conf = np.clip(np.random.normal(0.7, 0.1, size=X_ans.shape[0]), 0, 1)
emo_rate = np.clip(np.random.normal(0.1, 0.03, size=X_ans.shape[0]), 0, 1)
X_ans = np.hstack([X_ans, emo_conf.reshape(-1,1), emo_rate.reshape(-1,1)])
y_ans = ans['overall'].values

# Decision tree and random forest
dt = DecisionTreeRegressor(max_depth=5).fit(X_ans, y_ans)
rf = RandomForestRegressor(n_estimators=300, random_state=42).fit(X_ans, y_ans)
joblib.dump(dt, 'models/decision_dt.joblib')
joblib.dump(rf, 'models/decision_rf.joblib')

# XGBoost final model
dtrain = xgb.DMatrix(X_ans, label=y_ans)
params = { 'max_depth': 5, 'eta': 0.1, 'objective': 'reg:squarederror' }
bst = xgb.train(params, dtrain, num_boost_round=200)
bst.save_model('models/decision_xgb.json')

print('Models trained and saved.')
