{
  num: -5031, accuracy: true, basePower: 0, category: "Status", name: "Inner Peace", pp: 5,
  priority: 0, flags: {snatch: 1, heal: 1, metronome: 1},
  onHit(pokemon) {
    const healed = pokemon.hp < pokemon.maxhp && !!this.heal(this.modify(pokemon.maxhp, 0.5), pokemon);
    const boosted = !!this.boost({spa: 1, spd: 1}, pokemon);
    const cured = pokemon.cureStatus();
    return healed || boosted || cured;
  },
  secondary: null, target: "self", type: "Psychic", zMove: {effect: "clearnegativeboost"},
  contestType: "Beautiful",
  desc: "Heals the user by 50% of its max HP, cures its status and raises its Special Attack and Special Defense by 1.",
  shortDesc: "Heals 50%, cures status, +1 SpA and SpD.",
}
