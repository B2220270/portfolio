# %%
#データをダウンロード
import pandas as pd

#決定木
from sklearn.tree import DecisionTreeClassifier

#可視化
import pydotplus
from sklearn import tree
from six import StringIO
from IPython.display import Image


# %%
data = pd.read_csv('seiseki2.csv')
print(data)


# %%
#目的変数
Y = data['result']
#説明変数
X = data[['kokugo','shakai','sugaku','rika','ongaku','bijutu','taiiku','gika','eigo']]


# %%
clf = DecisionTreeClassifier(criterion = 'entropy',max_depth = 2,random_state = 0)
clf = clf.fit(X,Y)


# %%
dot_data = StringIO()
tree.export_graphviz(clf,out_file = dot_data,feature_names = X.columns,max_depth = 2,filled = True,rounded = True)
graph = pydotplus.graph_from_dot_data(dot_data.getvalue())
graph.write_png('tree.png')
Image(graph.create_png())


# %%
#データをダウンロード
import pandas as pd

#決定木
from sklearn.tree import DecisionTreeClassifier

#可視化
import pydotplus
from sklearn import tree
from six import StringIO
from IPython.display import Image

data = pd.read_csv('seiseki3.csv')
print(data)

#目的変数
Y = data['result']
#説明変数
X = data[['kokugo','shakai','sugaku','rika','ongaku','bijutu','taiiku','gika','eigo']]

#決定木のモデル生成
clf = DecisionTreeClassifier(criterion = 'entropy',max_depth = 2,random_state = 0)
clf = clf.fit(X,Y)

#決定木の可視化
dot_data = StringIO()
tree.export_graphviz(clf,out_file = dot_data,feature_names = X.columns,max_depth = 2,filled = True,rounded = True)
graph = pydotplus.graph_from_dot_data(dot_data.getvalue())
graph.write_png('tree.png')
Image(graph.create_png())
