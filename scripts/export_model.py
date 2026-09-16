"""Reproduce the showcase benchmark and export GaussianNB for browser inference."""
from pathlib import Path
import json,hashlib
import numpy as np,pandas as pd,sklearn
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix
P=Path(__file__).resolve().parents[1]
df=pd.read_csv(P/'research'/'original'/'Crop_recommendation.csv');X=df.drop(columns='label');y=df.label
train,test=train_test_split(np.arange(len(df)),test_size=.2,random_state=42,stratify=y)
models={'Gaussian Naive Bayes':GaussianNB(),'Random Forest':RandomForestClassifier(n_estimators=100,random_state=42),'Decision Tree':DecisionTreeClassifier(random_state=42)}
scores={}
for name,m in models.items():
 m.fit(X.iloc[train],y.iloc[train]);pred=m.predict(X.iloc[test]);scores[name]={'accuracy':accuracy_score(y.iloc[test],pred),'report':classification_report(y.iloc[test],pred,output_dict=True),'confusion':confusion_matrix(y.iloc[test],pred,labels=m.classes_).tolist()}
m=models['Gaussian Naive Bayes']
model={'labels':m.classes_.tolist(),'mean':m.theta_.tolist(),'variance':m.var_.tolist(),'prior':m.class_prior_.tolist()}
data={'model':model,'features':X.columns.tolist(),'ranges':[[float(X[c].min()),float(X[c].max())] for c in X],'profiles':{c:df[df.label==c].iloc[0][X.columns].astype(float).tolist() for c in m.classes_},'counts':y.value_counts().sort_index().to_dict(),'scores':scores,'rows':len(df),'train':len(train),'test':len(test),'version':sklearn.__version__}
(P/'docs'/'data.js').write_text('window.PROJECT_DATA='+json.dumps(data,separators=(',',':'))+';\n')
(P/'research'/'evaluation.json').write_text(json.dumps({'seed':42,'split':'stratified 80/20; model fit on train only','sha256':hashlib.sha256((P/'research'/'original'/'Crop_recommendation.csv').read_bytes()).hexdigest(),**{k:v for k,v in data.items() if k not in ['model','profiles']}},indent=2))
(P/'tests'/'fixtures.json').write_text(json.dumps([{'input':r.tolist(),'expected':p.tolist()} for r,p in zip(X.iloc[test].to_numpy(),m.predict_proba(X.iloc[test]))]))
print({k:round(v['accuracy'],4) for k,v in scores.items()})
