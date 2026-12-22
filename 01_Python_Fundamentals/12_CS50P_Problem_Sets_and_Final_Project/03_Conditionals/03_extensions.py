# Prompts user for file name, prints media type.
def main():
    file = input("File name: ").lower().strip().split(".")

    print(media_type_validator(file[-1]))


# Takes file_type, valiadtes and returns media type.
def media_type_validator(file_type):
    match file_type:
        case "gif":
            return "image/gif"

        case "jpg" | "jpeg":
            return "image/jpeg"

        case "png":
            return "image/png"

        case "pdf":
            return "application/pdf"

        case "txt":
            return "text/plain"

        case "zip":
            return "application/zip"

        case _:
            return "application/octet-stream"


if __name__ == "__main__":
    main()