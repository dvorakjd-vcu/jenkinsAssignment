import addThings

def testAddThings():
  if addThings.addThings(2, 2) != 4:
    raise RuntimeError("Test Failed")
