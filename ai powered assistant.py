import pandas as pd
import re
from google.colab import files
uploaded = files.upload()
df = pd.read_csv(&quot;experiment_13_study_materials.csv&quot;)
def tokenize(text):
return set(re.findall(r&quot;[a-zA-Z]+&quot;, str(text).lower()))
def retrieve_material(query):
query_words = tokenize(query)
scores = []
for _, row in df.iterrows():
searchable_text = &quot; &quot;.join([
row[&quot;Topic&quot;], row[&quot;Concept&quot;], row[&quot;Explanation&quot;], row[&quot;Keywords&quot;]
])
material_words = tokenize(searchable_text)
score = len(query_words &amp; material_words) / max(len(query_words), 1)
scores.append(score)
best_index = scores.index(max(scores))
if scores[best_index] == 0:
return None, 0
return df.iloc[best_index], scores[best_index]
def study_assistant(query):
material, score = retrieve_material(query)
if material is None:
print(&quot;No matching material found. Try another concept.&quot;)
return
print(&quot;\n----- PERSONALIZED STUDY NOTES -----&quot;)
print(&quot;Topic :&quot;, material[&quot;Topic&quot;])
print(&quot;Concept :&quot;, material[&quot;Concept&quot;])
print(&quot;Explanation :&quot;, material[&quot;Explanation&quot;])
print(&quot;Match score :&quot;, round(score * 100, 2), &quot;%&quot;)
print(&quot;\n----- QUICK QUIZ -----&quot;)
print(&quot;Question :&quot;, material[&quot;Quiz_Question&quot;])
print(&quot;Difficulty :&quot;, material[&quot;Difficulty&quot;])
print(&quot;Answer :&quot;, material[&quot;Answer&quot;])
print(&quot;Available concepts:&quot;, &quot;, &quot;.join(df[&quot;Concept&quot;].tolist()))
query = input(&quot;\nEnter a topic or concept to study: &quot;)
study_assistant(query)
print(&quot;\nStudy assistant session completed.&quot;)
print(&quot;Note: Matching is based on CSV keyword overlap, not a live Generative AI model.&quot;)
