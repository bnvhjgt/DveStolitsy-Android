// Compile against the patched native Life implementation, including its save codec.
#include "life.hpp"
#include <cassert>
#include <sstream>

#ifdef NDEBUG
#error "The journey tests require assertions enabled"
#endif

using namespace dv;

static std::string save(const Life& player) {
    std::ostringstream out;
    out << "TEST\n"; // Life records follow the main game header.
    player.encode(out);
    return out.str();
}

static Life load(const std::string& data) {
    Life restored;
    assert(restored.decode(data, 0, 0));
    return restored;
}

int main() {
    constexpr int moscow = 0, petersburg = 1, kazan = 4, vladivostok = 25, tver = 45;
    Life player;
    auto& route = player.journey;
    assert(route.visited.count() == 1 && route.visited[moscow]);
    assert(route.nearestNewCity() == tver);
    assert(!route.advance(5) && !route.start(moscow) && !route.start(russiaCityCount));

    // Moscow to Vladivostok is just over 6,400 km. The last leg must not overshoot.
    const int initialCash = player.pocket;
    assert(route.start(vladivostok));
    assert(!route.advance(-5) && !route.advance(101));
    for (int i = 0; i < 64; ++i) assert(route.advance(100));
    player = load(save(player));
    assert(route.city == moscow && route.destination == vladivostok && route.walked == 6400.);
    assert(!route.visited[vladivostok] && route.advance(100));
    assert(route.city == vladivostok && route.visited[vladivostok] && route.visited.count() == 2);
    assert(!route.walking() && route.walked == 0. && !route.advance(5));
    assert(player.pocket == initialCash);

    player = Life{};
    assert(route.start(kazan) && route.advance(5));
    assert(route.start(tver) && route.walked == 0.);
    route.cancel();
    assert(!route.walking() && !route.visited[tver]);
    assert(route.start(kazan) && route.advance(5));
    assert(!route.start(kazan) && route.walked == 5.);
    // Round the fare once, from the unrounded distance, for all three modes.
    assert(route.fare(kazan, 0) == 1794 && route.fare(kazan, 1) == 1794);
    assert(route.fare(kazan, 2) == 5742 && route.fare(petersburg, 1) == 1583);
    player.pocket = 1582;
    const auto before = save(player);
    assert(!route.buy(petersburg, 1, player.pocket));
    assert(!route.buy(moscow, 1, player.pocket));
    assert(!route.buy(tver, 3, player.pocket) && !route.buy(-1, 0, player.pocket));
    assert(save(player) == before);
    player.pocket = 1583;
    assert(route.buy(petersburg, 1, player.pocket));
    player = load(save(player));
    assert(route.city == petersburg && player.pocket == 0);
    assert(!route.walking() && route.walked == 0. && !route.visited[kazan]);
    assert(route.visited[petersburg] && route.visited.count() == 2);
    player.pocket = 1583;
    assert(route.buy(moscow, 1, player.pocket) && route.visited.count() == 2);

    // A complete passport includes cities beyond the first 64 bits.
    player = Life{};
    while (route.visited.count() < russiaCityCount) {
        const int next = route.nearestNewCity();
        assert(RussiaJourney::valid(next) && !route.visited[next]);
        assert(route.buy(next, 0, player.pocket) && route.visited[next]);
    }
    player = load(save(player));
    assert(route.visited.all() && route.nearestNewCity() == -1);

    // Old saves had no passport and wrote a literal backslash-n before EXTRA.
    player = load("TEST\nCITYV1 4\nWALKV1 25 105\n"
                  "LIFE3 1 2 30 1 12 0 3 1200\\nEXTRA 13 2 79.5\n");
    assert(route.city == kazan && route.destination == vladivostok && route.walked == 105.);
    assert(route.visited.count() == 2 && route.visited[kazan] && route.visited[moscow]);
    assert(player.housing.kind == 2 && player.service.daysServed == 12 && player.concerts.visits == 3);
    assert(player.owned == 13 && player.boat == 2 && player.riverD == 79.5);
    const auto upgraded = save(player);
    assert(upgraded.find("\nEXTRA 13 2 79.5\n") != std::string::npos);
    assert(save(load(upgraded)) == upgraded);

    // Early renewals extend the paid period, including across a save and reload.
    player.pocket = 2*9000;
    assert(player.housing.book(2, 8, player.pocket));
    player = load(save(player));
    assert(player.housing.nextRentDay == 60 && player.pocket == 9000);
    player.housing.tick(30, player.pocket);
    assert(player.pocket == 9000 && player.housing.kind == 2);
    player.housing.tick(60, player.pocket);
    assert(player.pocket == 0 && player.housing.nextRentDay == 90);
    assert(!player.housing.book(1, 65, player.pocket) && player.housing.nextRentDay == 90);
    player.pocket = 15000;
    assert(player.housing.book(4, 65, player.pocket));
    assert(player.pocket == 0 && player.housing.nextRentDay == 95);

    // A stale or truncated walk must not invalidate the rest of a legacy save.
    for (auto walk : {"4 5", "1 5000", "25 -1", "25", "999999 0"}) {
        player = load(std::string("TEST\nCITYV1 4\nWALKV1 ") + walk + "\nEXTRA 3 0 0\n");
        assert(route.city == kazan && !route.walking() && route.walked == 0. && player.owned == 3);
    }
    assert(!player.decode("TEST\nCITYV1 999999\n", 0, 0));
}
