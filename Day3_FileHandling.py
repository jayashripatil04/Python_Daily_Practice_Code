from datetime import datetime

def read_logs(file_path):
    with open(file_path,'r') as file:
        content = file.readlines()
    return content

def count_log_levels(content):
    specific_words = {"ERROR":0,"INFO":0,"WARNING":0}
    for lines in content:
        words_in_line = lines.split()
        for word in words_in_line:
            if "ERROR" in word:
                specific_words["ERROR"] += 1
            elif "INFO" in word:
                specific_words["INFO"] += 1
            elif "WARNING" in word:
                specific_words["WARNING"] += 1     
            
    return specific_words

def extract_error_lines(lines):
    error_lines = []
    for line in lines:
        word_in_lines = line.split()
        for word in word_in_lines:
            if word == "ERROR":
                error_lines.append(line)
                break
    
    return error_lines

def write_errors_to_file(error_lines, output_path):
    with open(output_path,'w') as file:
        file.writelines(error_lines)
    print("Error lines written to file successfully.**********")

def error_count_by_date1(error_lines):
    error_date_count = {}
    for word in error_lines:
        date = word[0:10]
        if date not in error_date_count:
            error_date_count[date] = 0
        error_date_count[date] += 1
    
    return error_date_count

def error_count_by_date2(content):
    error_date_count = {}
    for lines in content:
        if "ERROR" in lines:
            date = lines[0:10]
            if date not in error_date_count:
                error_date_count[date] = 0
            error_date_count[date] += 1
    
    return error_date_count

file_path = "c:/Users/GOKUL/Desktop/Code/Python/logs.txt"
print(read_logs(file_path))
print(count_log_levels(read_logs(file_path)))
print(extract_error_lines(read_logs(file_path)))
write_errors_to_file(extract_error_lines(read_logs(file_path)), "c:/Users/GOKUL/Desktop/Code/Python/error_only.txt")
print(error_count_by_date1(extract_error_lines(read_logs(file_path))))
print(error_count_by_date2(read_logs(file_path)))