
fun main() {
    print("Podaj imie: ")
    val name = readln()

    print("Podaj wiek: ")
    val age = readln().toIntOrNull()

    println("\nWitaj $name!")

    if (age == null) {
        println("Podaj poprawny wiek!")
    } else if (age >= 18) {
        println("Jestes pelnoletni!")
    } else {
        println("Nie jestes jeszcze pelnoletni.")
    }
}
