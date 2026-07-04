import traceback

try:
    with open('diary.txt', mode='a', encoding='utf-8') as f:
#         try:
#             print(input("What happened today? "), file=f)

#             while True:
#                 writer = input("What else? (type 'done for now' to stop): ")
#                 if writer.strip().lower() == "done for now":
#                     break

#                 print(writer, file=f)
#         except (EOFError, KeyboardInterrupt):
#             print("\nSession ended by user. Saving progress...")

# except OSError as e:
#     print(f"File system error: {e}")

# except Exception as e:
#     traceback.print_exc()

        f.write(input("What happened today? ") + "\n")

        while True:
            writer = input("What else? ")
            if writer == "done for now":
                break

            f.write(writer + "\n")

except Exception as e:
    trace_back = traceback.extract_tb(e.__traceback__)
    stack_trace = list()
    for trace in trace_back:
        stack_trace.append(f'File: {trace[0]}, Line: {trace[1]}, Func.Name: {trace[2]}, Message: {trace[3]}')
    print(f"Exception type: {type(e).__name__}")
    message = str(e)
    if message:
        print(f"Exception message: {message}")
    print(f"Stack trace: {stack_trace}")
