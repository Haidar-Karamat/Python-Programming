import argparse

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--physics", type=int, required=True, help="physics marks")
    parser.add_argument("--chemistry", type=int, required=True, help="chemistry marks")
    parser.add_argument("--maths", type=int, required=True, help="maths marks")
    parser.add_argument("--operation", help="operation",
                        choices=["add","avg",])

    args = parser.parse_args()
    print(args.chemistry)
    print(args.physics)
    print(args.maths)
    print(args.operation)

    s1 = int(args.chemistry)
    s2 = int(args.physics)
    s3 = int(args.maths)
    result = None

    if args.operation == 'avg':
        result = s1 + s2 + s3 /3
    elif args.operation == 'add':
        result = s1 + s2 + s3
    
    print("Result", result)


