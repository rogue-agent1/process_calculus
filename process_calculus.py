#!/usr/bin/env python3
"""Process Calculus — CCS/π-calculus inspired process algebra."""
import random

class Process:
    pass
class Nil(Process):
    def __repr__(self): return "0"
class Send(Process):
    def __init__(self, ch, val, cont=None): self.ch, self.val, self.cont = ch, val, cont or Nil()
    def __repr__(self): return f"{self.ch}!{self.val}.{self.cont}"
class Recv(Process):
    def __init__(self, ch, var, cont=None): self.ch, self.var, self.cont = ch, var, cont or Nil()
    def __repr__(self): return f"{self.ch}?{self.var}.{self.cont}"
class Par(Process):
    def __init__(self, p, q): self.p, self.q = p, q
    def __repr__(self): return f"({self.p} | {self.q})"
class Choice(Process):
    def __init__(self, p, q): self.p, self.q = p, q
    def __repr__(self): return f"({self.p} + {self.q})"

class Simulator:
    def __init__(self): self.log = []
    def step(self, proc):
        if isinstance(proc, Par):
            if isinstance(proc.p, Send) and isinstance(proc.q, Recv) and proc.p.ch == proc.q.ch:
                self.log.append(f"τ: {proc.p.ch}!{proc.p.val} → {proc.q.var}={proc.p.val}")
                return Par(proc.p.cont, proc.q.cont)
            if isinstance(proc.q, Send) and isinstance(proc.p, Recv) and proc.q.ch == proc.p.ch:
                self.log.append(f"τ: {proc.q.ch}!{proc.q.val} → {proc.p.var}={proc.q.val}")
                return Par(proc.p.cont, proc.q.cont)
        if isinstance(proc, Choice):
            chosen = random.choice([proc.p, proc.q])
            self.log.append(f"choice → {chosen}")
            return chosen
        return proc
    def run(self, proc, steps=10):
        for _ in range(steps):
            new = self.step(proc)
            if repr(new) == repr(proc): break
            proc = new
        return proc

if __name__ == "__main__":
    p = Par(Send("ch", "hello", Send("ch", "world")), Recv("ch", "x", Recv("ch", "y")))
    print(f"Initial: {p}")
    sim = Simulator()
    result = sim.run(p)
    print(f"Result: {result}")
    for entry in sim.log: print(f"  {entry}")
