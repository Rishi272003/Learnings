"""
In this file we will solely learn about the asyncio

1.What is synchronous tasks and what are asynchronous tasks
A synchronous taks is a program of fuction that stop at certain operations that needs intervention
a simplest example is I/O operations , a python program stops immediatly when some input is needed from the user
so that is a synchronous task

On the other hand when a task or program runs without any break or pause that is refered asynchorous tasks

Asynchronous isn't multithreading and parallelism 
the key difference between is
Concept           Core Focus                   Physical Requirement                          Analogy
Asynchronous      Progress / Waiting        Letting a single thread start a task,            A chef places a cake in the oven, leaves it to bake, 
                                             walk away while waiting for a response,         and chops vegetables while waiting.
                                             and return later.Works on a single CPU core. 

Multithreading    Worker Management         Spawning multiple computational workers          A restaurant hires three separate chefs
                                             (threads) to handle different parts             to work in the same kitchen
                                             of a program. Works on single or
                                              multiple CPU cores.

Parallelism       Simultaneous Execution    Executing multiple distinct computations at      Three chefs physically chopping three different 
                                             the exact same physical millisecond.            onions at the exact same instant.
                                             Requires multiple CPU cores or hardware.      
"""
# Uncomment/Read the snippet and do it by yourselffjisjflkdsjfldksjfldsfjdslkfj

# def synchronous_task():
#     user_input = input("This function does something and wait for I/O:")
#     return user_input

# def computation(a:int,b:int)->int:
#     print("This function does somthing>>>>")
#     return a+b
# if __name__=="__main__":
#     task = synchronous_task()
#     compute = computation(5,4)
#     print(compute)
#     print(task)

"""
For maiking a python program or function asynchronous we have to make functions -> co-routines.
These are nothing but a objects that can be suspened and resume later in mean time it can
pass controle to an event loop which can execute another coroutine 
"""

# import asyncio

# async def asynchronous_task():
#     return await input("This function does something and wait for I/O:")

# async def computation(a:int,b:int)->int:
#     return a+b

# if __name__=="__main__":
#     asyncio.run(asyncio.gather(asynchronous_task(),computation(4,5)))

"""
Here I expected that the program will not hault for input and jump to computation and than come back
to asynchronous_task but no!!
This is not how it looks, In python input stop the all current execution of cpu and wait for the user 
exactly thats why out above program will fails for the use case
So to take input while computation we have to create another thread
"""

# import asyncio

# async def asynchronous_taks():
#     user_input = await asyncio.to_thread(input,"This function does somthing and wait for I/O:")
#     return user_input

# async def computation(a:int,b:int)->int:
#     print(a+b) 

# async def main():
#     await asyncio.gather(asynchronous_taks(),computation(4,5))
# if __name__ == "__main__":
#     asyncio.run(main())