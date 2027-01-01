from step4_simple import SimpleMachine

if __name__ == "__main__":
    machine = SimpleMachine({"chips": 12}, {"chips": 1})
    print(machine.choose("chips"))
    machine.insert(20)
    print(machine.choose("chips"))
    print(machine.choose("chips"))
