# Name: Gagandeep Kaur
# Fun Fact: I write poetry and stories under the name 'SkyLimit'.

PROFILE = {
    "Name": "Gagandeep Kaur",
    "Program": "PhD student in Data Science & Engineering",
    "Interests": ["Machine Learning", "Biomedical Data", "Data Visualization", "AI for Good"]
}

def my_background():
    print("~~~~ Step into my little world: The World of SkyLimit ~~~~\n")
    
    # Introduction
    print(f"Hi! I am {PROFILE['Name']}, a {PROFILE['Program']}.")
    print("I paint life with words and data alike, weaving tiny patterns into stories,")
    print("where each line of poetry and each dataset carries a hidden melody.\n")
    
    # Hobbies
    print("A few things that keep me inspired every day:")
    hobbies = [
        "Reading novels that take me on little adventures",
        "Painting and letting colors tell their own story",
        "Writing poems and stories as 'SkyLimit'",
        "Hiking and enjoying the sky and earth together"
    ]
    for hobby in hobbies:
        print(f" - {hobby}")
    
    # Academic interests & Nature connection
    print("\nIn my academic journey, I explore " + ", ".join(PROFILE['Interests']) + ".")
    print("Just as nature shows patterns in rivers, clouds, and stars, science reveals patterns in data,")
    print("helping us understand the world and find connections between seemingly small details.\n")
    
    print("Curiosity, tiny experiments, and discovering the harmony between nature and science. That's my kind of magic.")

if __name__ == "__main__":
    my_background()
