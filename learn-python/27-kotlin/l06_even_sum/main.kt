
fun parse(text: String): Int? {
    return text.trim().toIntOrNull()
}

fun main() {
    repeat(2) {
        val line = readLine() ?: ""
        val n = parse(line)

        if (n == null) {
            println("Not a number")
        } else {
            println(n * 2)
        }
    }
}
