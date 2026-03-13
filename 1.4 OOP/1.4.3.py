class ClassName:
    def __init__(self, attribute1, attribute2):
        self.attribute1 = attribute1
        self.attribute2 = attribute2
    class_attribute = "Class Attribute"
object_name = ClassName("Value1", "Value2")
print(object_name.attribute1)
print(object_name.class_attribute)