import pandas as pd
data=[
    "When life gives you lemons, make lemonade!",
"She bought 2 lemons for $1 at Maven Market.",
"A dozen lemons will make a gallon of lemonade. [AllRecipes]",
"Lemon, lemon, lemons, lemon, lemon, lemons",
"He's running to the market to get a lemon - there's a great sale today.",
"Does Maven Market carry Eureka lemons or Meyer lemons?",
"An Arnold Palmer is half lemonade, half iced tea. [Wikipedia]",
"iced tea is my favorite"
    ]
df=pd.DataFrame(data,columns=['sentence'])
df['sentence_clean']=df['sentence'].str.lower()
df['sentence_clean'] = df['sentence_clean'].str.replace(r'\[.*?\]', '', regex=True)
df['sentence_clean'] = df['sentence_clean'].str.replace(r'[^\w\s]', '', regex=True)

print(df)