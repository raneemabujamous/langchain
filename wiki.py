# wiki_simple.py
from langchain_community.utilities import WikipediaAPIWrapper

wiki = WikipediaAPIWrapper(top_k_results=2, doc_content_chars_max=1500)  # tweak as you like
result = wiki.run("History of Jordan")
print(result)  # short concatenated summary of top pages
