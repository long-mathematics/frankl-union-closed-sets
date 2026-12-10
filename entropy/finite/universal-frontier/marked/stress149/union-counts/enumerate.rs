// Enumerate every collection of up to the allowed number of four-sets.
// A u128 stores the union closure on all subsets of a ground of size at most 7.
use std::collections::BTreeSet;

struct Catalogue {
    full: u32,
    cap: usize,
    fours: Vec<u32>,
    coordinates: Vec<Vec<(u128, u32)>>,
    proper_fives: u128,
    proper_sixes: u128,
    inside_caps: Vec<Vec<(u64, u32)>>,
    full_union_partners: Vec<u64>,
    max_pairs: Vec<u32>,
    profiles: BTreeSet<(usize, u32, u32, u32)>,
}

impl Catalogue {
    fn new(n: u32, cap: usize) -> Self {
        let full = (1 << n) - 1;
        let fours: Vec<u32> = (0..full).filter(|s: &u32| s.count_ones() == 4).collect();
        let bits_at_rank = |r| {
            (0..full)
                .filter(|s| s.count_ones() == r)
                .fold(0u128, |bits, s| bits | (1u128 << s))
        };
        let mut coordinates = Vec::new();
        let mut inside_caps = Vec::new();
        let mut full_union_partners = Vec::new();
        for &a in &fours {
            let mut steps = Vec::new();
            for i in 0..n {
                let step = 1 << i;
                if a & step != 0 {
                    let low = (0..=full)
                        .filter(|s| s & step == 0)
                        .fold(0u128, |bits, s| bits | (1u128 << s));
                    steps.push((low, step));
                }
            }
            coordinates.push(steps);
            let mut caps = Vec::new();
            for s in 0..full {
                if s & a != a || !(5..=6).contains(&s.count_ones()) {
                    continue;
                }
                let indexes = fours
                    .iter()
                    .enumerate()
                    .filter(|(_, b)| s & **b == **b)
                    .fold(0u64, |bits, (j, _)| bits | (1u64 << j));
                caps.push((indexes, if s.count_ones() == 5 { 4 } else { 6 }));
            }
            inside_caps.push(caps);
            full_union_partners.push(
                fours
                    .iter()
                    .enumerate()
                    .filter(|(_, b)| a | **b == full)
                    .fold(0u64, |bits, (j, _)| bits | (1u64 << j)),
            );
        }
        Self {
            full,
            cap,
            fours,
            coordinates,
            proper_fives: bits_at_rank(5),
            proper_sixes: bits_at_rank(6),
            inside_caps,
            full_union_partners,
            max_pairs: vec![0; cap + 1],
            profiles: BTreeSet::new(),
        }
    }

    fn visit(
        &mut self,
        first: usize,
        count: usize,
        chosen: u64,
        pairs: u32,
        closure: Option<u128>,
    ) {
        self.max_pairs[count] = self.max_pairs[count].max(pairs);
        if let Some(family) = closure {
            self.profiles.insert((
                count,
                pairs,
                (family & self.proper_fives).count_ones(),
                (family & self.proper_sixes).count_ones(),
            ));
        }
        if count == self.cap {
            return;
        }
        for j in first..self.fours.len() {
            let next = chosen | (1u64 << j);
            let new_pairs = pairs + (chosen & self.full_union_partners[j]).count_ones();
            let new_closure = closure.and_then(|family| {
                if self.inside_caps[j]
                    .iter()
                    .any(|(bits, cap)| (next & bits).count_ones() > *cap)
                {
                    return None;
                }
                // The bit indexed by S moves to S union {i} for each i in the new four-set.
                let mut images = family;
                for &(low, step) in &self.coordinates[j] {
                    images = (images & !low) | ((images & low) << step);
                }
                let next_family = family | images;
                if self.full == 127 && (next_family & self.proper_fives).count_ones() > 13 {
                    None
                } else {
                    Some(next_family)
                }
            });
            self.visit(j + 1, count + 1, next, new_pairs, new_closure);
        }
    }
}

fn main() {
    for (n, cap) in [(5, 4), (6, 6), (7, 9)] {
        let mut catalogue = Catalogue::new(n, cap);
        catalogue.visit(0, 0, 0, 0, Some(1)); // Start with the empty union.
        for (k, p, f, s) in catalogue.profiles {
            println!("{n} {k} {p} {f} {s}");
        }
        eprint!("{n}");
        for p in catalogue.max_pairs {
            eprint!(" {p}");
        }
        eprintln!();
    }
}
