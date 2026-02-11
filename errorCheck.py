import os
def analyze_log(someLog):

    countE = 0
    countI = 0
    countW = 0

    with open(someLog, 'r') as f: '''Gets the server log and counts the data'''
        for line in f:
            if "ERROR" in line:
                countE += 1
                print(countE)
            elif "INFO" in line:
                countI += 1
            elif "WARNING" in line:
                countW += 1

    with open("errorData.txt",'w') as j: '''Writes to new file'''
        j.write(f"Error Count: {countE}\n")
        j.write(f"INFO Count: {countI}\n")
        j.write(f"Warning Count: {countW}\n")
    return countE, countI, countW


def main():
    while True: 
        g = input("Please enter the filepath ")
        if os.path.exists(g):
            break
        else:
            print("File not found")    
    Analysis = analyze_log(g)

    print(f"Total Errors: {Analysis[0]} \n")
    print(f"Total Info: {Analysis[1]} \n")
    print(f"Total Warnings : {Analysis[2]} \n")
    
    if (Analysis[0] > 1):
        print("ALERT: Investigate system immediately")

if __name__=="__main__":
    main()