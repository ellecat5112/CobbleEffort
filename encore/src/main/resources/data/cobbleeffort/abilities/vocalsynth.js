{
  onModifyTypePriority: -1,
  onModifyType(move, pokemon) {
    if (!move.flags['sound'] || move.id === 'struggle' || pokemon.volatiles['dynamax']) return;
    const types = pokemon.getTypes();
    const t = types.find(x => x !== 'Music') || types[0];
    if (t === 'Shadow') return;
    move.type = t;
  },
  flags: {}, name: "Vocal Synth", rating: 3, num: -5101,
}
