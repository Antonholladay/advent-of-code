program = "brgvvbbrbvgbgbrggoogrrrgvborrbrrrogrvbgobrrrgrbgrbvgrvrrgbbbrgrvgbrgbbgoogbrgggrvrrrrrrvrbbogbbbvroovgrggvobrgbrorbogorbbbovoorogrrbgvrgrrroobrvrorrgggvbovbrbgrgbroovrogogrbgbvgoggvobgrvbvgoogroorgbrrvvrbgrgvovbgggvooorgrrvbbrbgbgbbrogogbovrrbborvrgogrogovrrbvrgrbggrrggggrbgbrvogbggrvgvrrbobrovgvbrvgbrobrrrrrbgrrbvrogrboogrorrbvbgrggrrbrrbborrrbgvgrbrgogvorrgbbgbgobvgrgbbggrrbrrbggrvgggvrovrroggrorrrvgrvovvvrrbbbrbrvbbvrrorgborbbgrggrbvvgvbbbgrbgoovvbgbvgogovrvrgggbggrorgggrrbboboobogrbbrrvgrbgbbvrbrogogbgrbbgvgorogbvgrgobvrvgooovrgovgrvgrgvbbbvggggrrrggoobvvvvrorvbgogrrbgbbrgvgrvbvggogbogvrrgrvobborvbrorborbrvgrrrroggggvggvgggbgbvbbrooggvgbbovrovrbrrroogobvobrvrggvgogororbggoobggbbooboovrvogorvvbggrbgrbrbgoggbbvrogoorogrgbbggorgbggggogbovrrgrbrobrgroobbggbgbrrgrrrbgbrgbbrvggrbvgroogrrrrrbbrgvgvgorovvvobbgoobovvrvgobroggbgbgbbbvrggbgorogogvrgggoboogvvvrrbbogorgrgrrorrrgrrrrvrgbrbbgrrgvggvogogbvororrrobggrrogovbbrobogbbovrrgrgvgrrrorvgbrbbgbgrvorrrbvoovrggbvbgrgvrorvobvgrrgvgrrovbrbgvbbobgrggogbborrrrbrrbbgogovrrrogoggrovrrgrrvgvggvgrobbobvoovrggo"

inital = 1 #inital location
final = 0 #final location

steps = 0
for i, char in enumerate(program):
    match char: #get a unique value for all letters by setting "r" to start at 1
        case "r":
            final = 1
        case "o":
            final = 2
        case "y":
            final = 3
        case "g":
            final = 4
        case "b":
            final = 5
        case "v":
            final = 6
    
    if (final > inital):
        steps += final - inital #go forward to the next letter
    else:
        steps += final - inital + 6 #go to the next rotation of "roygbv"

    inital = final


print("")
print("program takes: " + str(steps) + " steps")
print("")
print("longest program has: " + str(6*len(program)-5) + " steps") 
#maximum distance from one length to the next is always 6 except for the 5 instances of a colour swap (assuming all colours are present)
print("")
