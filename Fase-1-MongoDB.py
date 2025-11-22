use catalogoProductos
switched to db catalogoProductos
db.productos.insertOne({
  nombre: "Producto de prueba",
  categoria: "Ropa",
  marca: "Nike",
  precio: 50000,
  colores: ["negro", "rojo"],
  tallas: ["S", "M", "L"],
  stock: 120,
  fecha_ingreso: new Date()
});
{
  acknowledged: true,
  insertedId: ObjectId('68166a384886066efbc3f254')
}
for (let i = 1; i <= 100; i++) {
  let categoria = i % 2 === 0 ? "Ropa" : "Electrónica";
  let producto = {
    nombre: categoria === "Ropa" ? "Camiseta " + i : "Audífonos " + i,
    categoria: categoria,
    marca: categoria === "Ropa"
      ? (i % 3 === 0 ? "Nike" : "Adidas")
      : (i % 2 === 0 ? "Sony" : "Samsung"),
    precio: Math.floor(Math.random() * 150000) + 20000, // entre 20.000 y 170.000
    colores: categoria === "Ropa" ? ["rojo", "negro", "blanco"] : [],
    tallas: categoria === "Ropa" ? ["S", "M", "L", "XL"] : [],
    stock: Math.floor(Math.random() * 300),
    fecha_ingreso: new Date()
  };
  db.productos.insertOne(producto);
}
{
  acknowledged: true,
  insertedId: ObjectId('68166a794886066efbc3f2b8')
}
db.productos.countDocuments();
101
db.productos.find().limit(10).pretty();
{
  _id: ObjectId('68166a384886066efbc3f254'),
  nombre: 'Producto de prueba',
  categoria: 'Ropa',
  marca: 'Nike',
  precio: 50000,
  colores: [
    'negro',
    'rojo'
  ],
  tallas: [
    'S',
    'M',
    'L'
  ],
  stock: 120,
  fecha_ingreso: 2025-05-03T19:10:48.293Z
}
{
  _id: ObjectId('68166a704886066efbc3f255'),
  nombre: 'Audífonos 1',
  categoria: 'Electrónica',
  marca: 'Samsung',
  precio: 41758,
  colores: [],
  tallas: [],
  stock: 292,
  fecha_ingreso: 2025-05-03T19:11:44.227Z
}
{
  _id: ObjectId('68166a704886066efbc3f255'),
  nombre: 'Audífonos 1',
  categoria: 'Electrónica',
  marca: 'Samsung',
  precio: 41758,
  colores: [],
  tallas: [],
  stock: 292,
  fecha_ingreso: 2025-05-03T19:11:44.227Z
}
{
  _id: ObjectId('68166a704886066efbc3f256'),
  nombre: 'Camiseta 2',
  categoria: 'Ropa',
  marca: 'Adidas',
  precio: 133256,
  colores: [
    'rojo',
    'negro',
    'blanco'
  ],
  tallas: [
    'S',
    'M',
    'L',
    'XL'
  ],
  stock: 290,
  fecha_ingreso: 2025-05-03T19:11:44.323Z
}
{
  _id: ObjectId('68166a704886066efbc3f257'),
  nombre: 'Audífonos 3',
  categoria: 'Electrónica',
  marca: 'Samsung',
  precio: 75138,
  colores: [],
  tallas: [],
  stock: 85,
  fecha_ingreso: 2025-05-03T19:11:44.421Z
}{
  _id: ObjectId('68166a704886066efbc3f258'),
  nombre: 'Camiseta 4',
  categoria: 'Ropa',
  marca: 'Adidas',
  precio: 27006,
  colores: [
    'rojo',
    'negro',
    'blanco'
  ],
  tallas: [
    'S',
    'M',
    'L',
    'XL'
  ],
  stock: 1,
  fecha_ingreso: 2025-05-03T19:11:44.520Z
}
{
  _id: ObjectId('68166a704886066efbc3f259'),
  nombre: 'Audífonos 5',
  categoria: 'Electrónica',
  marca: 'Samsung',
  precio: 93348,
  colores: [],
  tallas: [],
  stock: 40,
  fecha_ingreso: 2025-05-03T19:11:44.617Z
}
{
  _id: ObjectId('68166a704886066efbc3f25a'),
  nombre: 'Camiseta 6',
  categoria: 'Ropa',
  marca: 'Nike',
  precio: 140496,
  colores: [
    'rojo',
    'negro',
    'blanco'
  ],
  tallas: [
    'S',
    'M',
    'L',
    'XL'
  ],
  stock: 153,
  fecha_ingreso: 2025-05-03T19:11:44.714Z
}
{
  _id: ObjectId('68166a704886066efbc3f25b'),
  nombre: 'Audífonos 7',
  categoria: 'Electrónica',
  marca: 'Samsung',
  precio: 41518,
  colores: [],
  tallas: [],
  stock: 123,
  fecha_ingreso: 2025-05-03T19:11:44.809Z
}
{
  _id: ObjectId('68166a704886066efbc3f25c'),
  nombre: 'Camiseta 8',
  categoria: 'Ropa',
  marca: 'Adidas',
  precio: 136538,
  colores: [
    'rojo',
    'negro',
    'blanco'
  ],
  tallas: [
    'S',
    'M',
    'L',
    'XL'
  ],
  stock: 61,
  fecha_ingreso: 2025-05-03T19:11:44.907Z
}
{
  _id: ObjectId('68166a714886066efbc3f25d'),
  nombre: 'Audífonos 9',
  categoria: 'Electrónica',
  marca: 'Samsung',
  precio: 63113,
  colores: [],
  tallas: [],
  stock: 259,
  fecha_ingreso: 2025-05-03T19:11:45.003Z
}Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>// Buscar todas las camisetas de la marca Nike
db.productos.find({ categoria: "Ropa", marca: "Nike" }).pretty();
}Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.updateOne(
  { nombre: "Camiseta 6" },
  { $set: { precio: 99999 } }
);
Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.deleteOne({ nombre: "Producto de prueba" });
Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.find({ precio: { $gt: 100000 } }).pretty();
Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.find({
  categoria: "Electrónica",
  stock: { $gte: 50, $lte: 100 }
}).pretty();
Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.find({
  $or: [
    { marca: "Sony" },
    { precio: { $lt: 30000 } }
  ]
}).pretty();
Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.aggregate([
  { $group: { _id: "$categoria", total: { $sum: 1 } } }
]);
Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.aggregate([
  { $group: { _id: "$categoria", promedioPrecio: { $avg: "$precio" } } }
]);
Atlas atlas-mh0hmj-shard-0 [primary] catalogoProductos>db.productos.aggregate([
  { $group: { _id: "$marca", stockTotal: { $sum: "$stock" } } }
]);





