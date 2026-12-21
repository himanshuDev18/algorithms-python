def subsets( input_list:list, subset:list, counter:int ,all_subsets:list):

    if counter == len(input_list):
        all_subsets.append(subset.copy())
        return

    subset.append(input_list[counter])

    subsets(input_list,subset,counter+1,all_subsets)

    subset.pop()
    subsets(input_list,subset,counter+1,all_subsets)

    return all_subsets


if __name__ == "__main__":

    input_list=list(map(int,input("Enter Space  seperated values :").split(" ")))
    subsets=subsets(input_list,[],0,[])
    for subset in subsets:
        print(subset)


