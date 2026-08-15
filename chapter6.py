print("Content-Type: text/html\n")

print("""
<html>
<body>
<h2>Squares of Numbers</h2>

<table border="1">
<tr>
<th>Number</th>
<th>Square</th>
</tr>
""")

for i in range(1, 11):
    print(f"<tr><td>{i}</td><td>{i**2}</td></tr>")

print("""
</table>
</body>
</html>
""")
