from datasets import load_dataset

ds = load_dataset("microsoft/wiki_qa")
#print(ds.column_names)
# print(ds["train"][0])
# print(ds["validation"][0])
print(ds["test"][0])
# print(ds["train"].num_rows)
# print(ds["validation"].num_rows)
# print(ds["test"].num_rows)
# print(ds["train"].features)
# print(ds["validation"].features)
# print(ds["test"].features)
# print(ds["train"].shape)
# print(ds["validation"].shape)
# print(ds["test"].shape)
# print(ds["train"].info)
# print(ds["validation"].info)
# print(ds["test"].info)
# print(ds["train"].description)
# print(ds["validation"].description)
# print(ds["test"].description)


# print(ds["train"][:5])
# print(ds["validation"][:5])
# print(ds["test"][:5])

