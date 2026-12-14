package main

import "fmt"

func main() {
    var name string
    var age int

    fmt.Print("Podaj imie: ")
    fmt.Scan(&name)

    fmt.Print("Podaj wiek: ")
    fmt.Scan(&age)

    fmt.Println("\nCzesc,", name)
    fmt.Println("Masz", age, "lat.")

    if age >= 18 {
        fmt.Println("Jestes pelnoletni!")
    } else {
        fmt.Println("Nie jestes jeszcze pelnoletni.")
    }
}
