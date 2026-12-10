// Read "q a b excluded" rows on stdin. b = 0 denotes a single four-set.
// Check every concrete mask pair, including pairs with a previously excluded endpoint.
use std::collections::HashMap;
use std::io::{self, BufRead};

fn ordered(mut a: u16, mut b: u16) -> (u16, u16) {
    // Sort the two dimer blocks and the twelve singleton columns by the
    // membership of their labeled coordinates in the two distinguished rows.
    if (a & 3, b & 3) > ((a >> 2) & 3, (b >> 2) & 3) {
        a = (a & !15) | ((a & 3) << 2) | ((a >> 2) & 3);
        b = (b & !15) | ((b & 3) << 2) | ((b >> 2) & 3);
    }
    let mut columns = [0u8; 12];
    for (i, col) in columns.iter_mut().enumerate() {
        *col = (((a >> (4 + i)) & 1) * 2 + ((b >> (4 + i)) & 1)) as u8;
    }
    columns.sort_unstable();
    let (mut s, mut t) = (a & 15, b & 15);
    for (i, col) in columns.iter().enumerate() {
        s |= u16::from(col >> 1) << (4 + i);
        t |= u16::from(col & 1) << (4 + i);
    }
    (s, t)
}

fn pair(a: u16, b: u16) -> (u16, u16) {
    ordered(a, b).min(ordered(b, a))
}

fn eligible(a: u16) -> bool {
    a.count_ones() == 4 && a & 3 != 2 && (a >> 2) & 3 != 2 && (a & !10).count_ones() >= 3
}

fn main() {
    let mut verdicts = HashMap::new();
    for line in io::stdin().lock().lines() {
        let line = line.expect("record");
        let v: Vec<u16> = line
            .split_whitespace()
            .map(|s| s.parse().expect("integer"))
            .collect();
        assert!(v.len() == 4 && (21..=25).contains(&v[0]) && v[3] <= 1);
        let (a, b) = (v[1], v[2]);
        assert!(eligible(a) && (b == 0 || (eligible(b) && a != b)));
        let key = if b == 0 { ordered(a, 0) } else { pair(a, b) };
        assert!(
            verdicts.insert((v[0], key), v[3] != 0).is_none(),
            "duplicate orbit"
        );
    }
    let masks: Vec<u16> = (1..=u16::MAX).filter(|&s| eligible(s)).collect();
    assert_eq!(masks.len(), 1157);
    for q in 21..=25 {
        let active: Vec<_> = masks
            .iter()
            .map(|&a| !verdicts[&(q, ordered(a, 0))])
            .collect();
        let (mut tested, mut open, mut endpoints) = (0, 0, vec![false; masks.len()]);
        for (i, &a) in masks.iter().enumerate() {
            for (j, &b) in masks[..i].iter().enumerate() {
                tested += 1;
                if !active[i] || !active[j] || verdicts[&(q, pair(a, b))] {
                    continue;
                }
                open += 1;
                endpoints[i] = true;
                endpoints[j] = true;
                // Sparse-pair argument: at most one member can meet a dimer.
                assert!(a & 15 == 0 || b & 15 == 0);
                if a & 15 == 0 && b & 15 == 0 {
                    assert!((a & b).count_ones() <= 1);
                }
            }
        }
        assert_eq!(tested, 668746);
        let bound = if open == 0 {
            usize::from(active.iter().any(|&v| v))
        } else {
            // Each isolated four-set uses six distinct pairs of the twelve singleton points.
            let mut pure = 0;
            let mut mixed = 0;
            for (i, &a) in masks.iter().enumerate() {
                if endpoints[i] && a & 15 == 0 {
                    pure += 1;
                }
                if endpoints[i] && a & 15 != 0 {
                    mixed = 1;
                }
            }
            pure.min(66 / 6) + mixed
        };
        assert!(bound < usize::from(q));
        println!("q={q}: {tested} concrete pairs, {open} left by the recorded verdicts, at most {bound} four-sets");
    }
}
