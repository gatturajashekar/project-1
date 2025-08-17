checklist=["academic classes","lunch","gym","python practice","walking","dinner","academic revision"]
completed_tasks=[]
incompleted_tasks=[]
for task in checklist:
        status=input(f"did you complete '{task}'? (yes/no): ").lower()
        if status=="yes":
                completed_tasks.append(task)
        else:
                incompleted_tasks.append(task)
print("\n completed tasks:")
for task in completed_tasks:
        print(f"- '{task}'")
print("\n incompleted tasks")
for task in incompleted_tasks:
        print(f"-'{task}'")
