def unique_array(array):
    list2=[]
    flag=False
    for  items in array:
        if items not in list2:
        	list2.append(items)
        else:
        	flag=True
        	break
    return flag
l=eval(input("Enter a list of integers enclosed in Square brackets=="))
result=unique_array(l)
print(result)