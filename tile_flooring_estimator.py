def get_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("❌ Please enter a valid number.")

def tile_floor_estimator():
    print("🧱 Tile Flooring Estimator\n")

    # Room dimensions
    room_length = get_float("Enter room length (in feet): ")
    room_width = get_float("Enter room width (in feet): ")

    # Tile dimensions
    tile_length = get_float("Enter tile length (in feet): ")
    tile_width = get_float("Enter tile width (in feet): ")

    tile_price = get_float("Enter price per tile (₹): ")

    room_area = room_length * room_width
    tile_area = tile_length * tile_width

    tiles_needed = room_area / tile_area
    buffer_tiles = tiles_needed * 0.1  # 10% extra
    total_tiles = round(tiles_needed + buffer_tiles)

    total_cost = total_tiles * tile_price

    print("\n📐 Estimate Summary")
    print("-" * 30)
    print(f"Room Area       : {room_area:.2f} sq.ft")
    print(f"Tile Size       : {tile_length:.2f} x {tile_width:.2f} ft")
    print(f"Tiles Needed    : {tiles_needed:.2f} (+10% buffer)")
    print(f"Total Tiles     : {total_tiles} tiles")
    print(f"Price per Tile  : ₹{tile_price:.2f}")
    print(f"Estimated Cost  : ₹{total_cost:,.2f}")
    print("-" * 30)

# Run the estimator
tile_floor_estimator()
