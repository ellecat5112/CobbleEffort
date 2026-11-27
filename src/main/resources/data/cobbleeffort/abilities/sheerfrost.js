{
onModifyMove(move) {
  move.ignoreAbility = true;
},
onDamagingHit(damage, target, source, move) {
  if (this.checkMoveMakesContact(move, source, target) && this.randomChance(3, 10)) {
    source.trySetStatus('frz', target);
  }
},
onSourceDamagingHit(damage, target, source, move) {
  if (target !== source && this.checkMoveMakesContact(move, source, target) && this.randomChance(3, 10)) {
    target.trySetStatus('frz', source);
  }
},
flags: {},
name: "Sheer Frost",
rating: 3.5,
num: -3064
}
