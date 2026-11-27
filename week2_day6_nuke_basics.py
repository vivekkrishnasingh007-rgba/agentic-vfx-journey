import nuke

nuke.createNode("CheckerBoard2")
nuke.createNode("Blur")
nuke.createNode("Grade")

for node in nuke.allNodes():
    if node.Class() == "Blur":
        node["size"].setValue(15)
        print("Updated Blur node:", node.name(), "| New size:", node["size"].value())
    else:
        print("Other node:", node.name(), "| Class:", node.Class())