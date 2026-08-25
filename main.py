from pyscript import document

Name = "Sean Lee"
Age = 15
Height = 5.5
Countries = ["South Korea", "Italy", "New Zealand"] 
Student_Type = False
Favorite_Fruits = {"Mango", "Strawberry", "Banana", "Grape", "Orange"}   
Days_Of_The_Week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

Profile_Details = {
    "Color": "Blue",
    "Car_Brand": "Toyota",
    "Shoe_Size": 9.5,
    "Best_Friend": "Deion/Kaleb"
}

Output = f"""
<h1>Hi, I'm Sean!</h1>

<div class="data-item">
    <label>Name</label>
    <div class="data-box"><span>{Name}</span><span class="data-type">{type(Name).__name__}</span></div>
</div>
<div class="data-item">
    <label>Age</label>
    <div class="data-box"><span>{Age}</span><span class="data-type">{type(Age).__name__}</span></div>
</div>
<div class="data-item">
    <label>Height</label>
    <div class="data-box"><span>{Height}</span><span class="data-type">{type(Height).__name__}</span></div>
</div>
<div class="data-item">
    <label>Countries</label>
    <div class="data-box"><span>{Countries}</span><span class="data-type">{type(Countries).__name__}</span></div>
</div>
<div class="data-item">
    <label>Student Type</label>
    <div class="data-box"><span>{Student_Type}</span><span class="data-type">{type(Student_Type).__name__}</span></div>
</div>
<div class="data-item">
    <label>Favorite Fruits</label>
    <div class="data-box"><span>{Favorite_Fruits}</span><span class="data-type">{type(Favorite_Fruits).__name__}</span></div>
</div>
<div class="data-item">
    <label>Days Of The Week</label>
    <div class="data-box"><span>{Days_Of_The_Week}</span><span class="data-type">{type(Days_Of_The_Week).__name__}</span></div>
</div>
<div class="data-item">
    <label>Profile Details</label>
    <div class="data-box"><span>{Profile_Details}</span><span class="data-type">{type(Profile_Details).__name__}</span></div>
</div>
"""

document.querySelector("#output").innerHTML = Output