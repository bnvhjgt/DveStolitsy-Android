#pragma once
#include "russia_cities.hpp"
#include <bitset>
#include <sstream>
#include <string>

namespace dv {
// City IDs are save-file indices. Append new cities, never reorder them.
struct RussiaJourney {
    int city = 0;
    int destination = -1;
    double walked = 0.;
    std::bitset<russiaCityCount> visited{1}; // A new game starts in Moscow.

    bool walking() const { return destination >= 0; }
    static bool valid(int id) { return id >= 0 && id < russiaCityCount; }

    int nearestNewCity() const {
        double best = 1e9;
        int result = -1;
        for (int i = 0; i < russiaCityCount; ++i) {
            if (visited[i]) continue;
            double km = russiaDistanceKm(city, i);
            if (km < best) { best = km; result = i; }
        }
        return result;
    }

    bool start(int to) {
        if (!valid(to) || to == city || to == destination) return false;
        destination = to;
        walked = 0.;
        return true;
    }

    void cancel() {
        destination = -1;
        walked = 0.;
    }

    bool advance(int km) {
        if (!walking() || (km != 5 && km != 100)) return false;
        walked += km;
        if (walked >= russiaDistanceKm(city, destination)) arrive(destination);
        return true;
    }

    int fare(int to, int mode) const {
        if (!valid(to) || to == city || mode < 0 || mode > 2) return 0;
        return int(russiaDistanceKm(city, to) * (mode == 2 ? 8. : 2.5) + .5);
    }

    bool buy(int to, int mode, int& pocket) {
        int cost = fare(to, mode);
        if (!cost || pocket < cost) return false;
        pocket -= cost;
        arrive(to);
        return true;
    }

    void encode(std::ostream& out) const {
        out << "CITYV1 " << city << '\n'
            << "WALKV1 " << destination << ' ' << walked << '\n'
            << "PASSV1 " << visited << '\n';
    }

    bool decode(const std::string& data) {
        // Parse one record at a time. A short WALKV1 must not consume a later field.
        auto record = [&](const std::string& key) {
            auto pos = data.find("\n" + key + " ");
            if (pos == std::string::npos) return std::string{};
            pos += key.size() + 2;
            return data.substr(pos, data.find('\n', pos) - pos);
        };
        RussiaJourney loaded;
        auto location = record("CITYV1");
        if (!location.empty() && (!(std::istringstream(location) >> loaded.city) || !valid(loaded.city)))
            return false;
        auto walk = record("WALKV1");
        if (!walk.empty()) {
            std::istringstream in(walk);
            if (!(in >> loaded.destination >> loaded.walked) ||
                !valid(loaded.destination) || loaded.destination == loaded.city ||
                !(loaded.walked >= 0. && loaded.walked < russiaDistanceKm(loaded.city, loaded.destination)))
                loaded.cancel(); // Repair obsolete routes without rejecting the rest of the save.
        }
        auto stamps = record("PASSV1");
        if (stamps.size() <= russiaCityCount && stamps.find_first_not_of("01") == std::string::npos)
            loaded.visited = std::bitset<russiaCityCount>(stamps);
        loaded.visited.set(0);
        loaded.visited.set(loaded.city);
        *this = loaded;
        return true;
    }

private:
    void arrive(int to) {
        city = to;
        visited.set(city);
        cancel();
    }
};

struct RussiaMenu {
    enum Prompt { None, ReplaceWalk, CancelWalk, BuyTicket };
    Prompt prompt = None;
    int mode = 1;
    static constexpr int rows = 5;
};
}
