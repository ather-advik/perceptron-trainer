import unittest
from perceptron_trainer import solve
INPUT={'X': [[-1], [1]], 'y': [-1, 1]}
EXPECTED=([2.0], 0.0)
class TestProject(unittest.TestCase):
 def test_reference_case(self):
  result=(lambda: solve(**INPUT))()
  if isinstance(EXPECTED,float): self.assertAlmostEqual(result,EXPECTED,places=5)
  elif isinstance(EXPECTED,tuple):
   self.assertEqual(result[0],EXPECTED[0]); self.assertAlmostEqual(result[1],EXPECTED[1],places=5)
  elif isinstance(EXPECTED,list) and EXPECTED and isinstance(EXPECTED[0],float):
   self.assertEqual(result[0],EXPECTED[0]); self.assertAlmostEqual(result[1],EXPECTED[1],places=5)
  else: self.assertEqual(result,EXPECTED)
 def test_bad_input(self):
  with self.assertRaises((TypeError,ValueError,KeyError,ZeroDivisionError)): solve()
if __name__=="__main__": unittest.main()


