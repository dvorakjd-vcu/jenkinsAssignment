import addThings

def test_AddThings():
  if addThings.addThings(2, 2) != 4:
    raise RuntimeError("Test Failed")
