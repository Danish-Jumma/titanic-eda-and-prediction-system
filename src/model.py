from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

def train_model(df):
    x = df[['pclass', 'sex', 'age', 'fare']]
    y = df['survived']
    
    x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2)
    
    model = LogisticRegression()
    # Training Process
    model.fit(x_train, y_train)
    
    # Testing Phase
    accuracy = model.score(x_test, y_test)
    
    return accuracy