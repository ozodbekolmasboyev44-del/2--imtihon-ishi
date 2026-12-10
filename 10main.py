students = (
    ("Ali", 85),
    ("Vali", 55),
    ("Sami", 92),
    ("Karim", 68),
    ("Anvar", 75),
)

otgan_soni = 0
jami_ball = 0

for ism, ball in students:

  print(f"Talaba: {ism}, Ball: {ball}")

  if ball >= 70:
    print(f"  -> {ism}: Imtihondan o'tdi")
    otgan_soni += 1
  else:
    print(f"  -> {ism}: Imtihondan o'tmadi")

  jami_ball += ball

ortacha_ball = jami_ball / len(students)

print("-" * 35)
print(f"Imtihondan o'tgan talabalar soni: {otgan_soni}")
print(f"Barcha talabalarning o'rtacha bali: {ortacha_ball:.2f}")