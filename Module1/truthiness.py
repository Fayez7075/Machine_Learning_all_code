simples=  [0, 1, "", "text", [], [1], {}, {"k": 1}, None]
for item in simples:
    if item:
        print(repr(item),"= true")
    else:
      print(repr(item),"=false") 


