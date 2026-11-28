{
onStart(pokemon) {
  pokemon.abilityState.slumberPending = true;
  this.add('-ability', pokemon, 'Slumbering Aura');
},
onResidualOrder: 28,
onResidualSubOrder: 3,
onResidual(pokemon) {
  if (!pokemon.abilityState.slumberPending) return;
  pokemon.abilityState.slumberPending = false;
  for (const target of this.getAllActive()) {
    if (target === pokemon || target.fainted || target.status) continue;
    target.trySetStatus('slp', pokemon);
  }
},
flags: {},
name: "Slumbering Aura",
rating: 4,
num: -3072
}
